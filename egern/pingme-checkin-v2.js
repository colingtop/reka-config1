// PingMe 签到（Egern 原生版）
// 逻辑来源：ZenmoFeiShi/Qx 原作、fmz200/wool_scripts PingMeSignin.js（奶思修改）
// 抓参：http_request 匹配 api.pingmeapp.net/app/queryBalanceAndBonus，存本机 ctx.storage
// 签到：schedule 读 storage，MD5 签名后调 checkIn + videoBonus(最多5次)
// 凭据只存手机本机，不进仓库、不经聊天。通知/日志不输出凭据。
const CK_KEY = 'pingme_capture_v3';
const SECRET = '0fOiukQq7jXZV2GRi9LGlO'; // 原脚本公开的签名盐，非用户凭据
const MAX_VIDEO = 5;
const VIDEO_DELAY = 8000;
const sleep = ms => new Promise(r => setTimeout(r, ms));

export default async function (ctx) {
  if (ctx.request && ctx.request.url && ctx.request.url.includes('/app/queryBalanceAndBonus')) {
    return capture(ctx);
  }
  return checkin(ctx);
}

function capture(ctx) {
  try {
    const headers = {};
    const h = ctx.request.headers || {};
    if (typeof h.forEach === 'function') h.forEach((v, k) => { headers[k] = v; });
    else if (typeof h.entries === 'function') for (const [k, v] of h.entries()) headers[k] = v;
    else Object.keys(h).forEach(k => { headers[k] = h[k]; });
    if (typeof h.get === 'function') {
      for (const n of ['User-Agent','Accept','Accept-Language','Accept-Encoding','Content-Type','Cookie','Authorization','Host','Connection']) {
        try { const v = h.get(n); if (v) headers[n] = v; } catch (e) {}
      }
    }
    const data = { paramsRaw: parseRawQuery(ctx.request.url), headers };
    const old = ctx.storage.get(CK_KEY);
    ctx.storage.set(CK_KEY, JSON.stringify(data));
    if (true) { // v2: 命中即通知，方便确认抓参触发
      ctx.notify({ title: 'PingMe 签到', body: '✅ 参数获取成功（v2），之后每天自动签到' });
    }
  } catch (e) {
    ctx.notify({ title: 'PingMe 签到', body: '❌ 参数获取失败，请重试打开 PingMe' });
  }
  return; // 放行原请求
}

async function checkin(ctx) {
  const msgs = [];
  let capture = null;
  const raw = (ctx.env && ctx.env.PINGME_CAPTURE) || ctx.storage.get(CK_KEY);
  if (!raw) {
    ctx.notify({ title: 'PingMe 签到', body: '❌ 未抓到参数：开着松鼠 VPN 打开 PingMe 进「我的」一次' });
    return;
  }
  try { capture = JSON.parse(raw); } catch (e) {
    ctx.notify({ title: 'PingMe 签到', body: '❌ 参数损坏，请重新打开 PingMe 抓参' });
    return;
  }
  const headers = buildHeaders(capture);
  const api = async path => {
    const resp = await ctx.http.get(buildUrl(path, capture), { headers, timeout: 30000 });
    return resp.json();
  };
  try {
    const before = await api('queryBalanceAndBonus').catch(() => null);
    if (before && before.retcode === 0) msgs.push(`运行前余额：${before.result.balance} Coins`);
    const ci = await api('checkIn');
    msgs.push(ci.retcode === 0
      ? `✅ 签到：${String(ci.result?.bonusHint || ci.retmsg || '成功').replace(/\n/g, ' ')}`
      : `⚠️ 签到：${ci.retmsg || '未知'}`);
    const doVideo = !(ctx.env && String(ctx.env.PINGME_VIDEO).toLowerCase() === 'false');
    if (doVideo) {
      for (let i = 1; i <= MAX_VIDEO; i++) {
        await sleep(i === 1 ? 1500 : VIDEO_DELAY);
        try {
          const v = await api('videoBonus');
          if (v.retcode === 0) msgs.push(`🎬 视频${i}：+${v.result?.bonus ?? '?'} Coins`);
          else { msgs.push(`⏸ 视频${i}：${v.retmsg || '已达上限'}`); break; }
        } catch (e) { msgs.push(`❌ 视频${i}：请求失败`); break; }
      }
    }
    const after = await api('queryBalanceAndBonus').catch(() => null);
    if (after && after.retcode === 0) msgs.unshift(`💰 最新余额：${after.result.balance} Coins`);
    ctx.notify({ title: 'PingMe 签到 🎉', body: msgs.join('\n') });
  } catch (e) {
    ctx.notify({ title: 'PingMe 签到 ❌', body: msgs.concat('任务失败：网络或参数失效，打开 PingMe 重新抓参').join('\n') });
  }
}

function parseRawQuery(url) {
  const q = (url.split('?')[1] || '').split('#')[0];
  const map = {};
  q.split('&').forEach(pair => {
    const i = pair.indexOf('=');
    if (i > 0) map[pair.slice(0, i)] = pair.slice(i + 1);
  });
  return map;
}
function utcSignDate() {
  const n = new Date(), p = x => String(x).padStart(2, '0');
  return `${n.getUTCFullYear()}-${p(n.getUTCMonth() + 1)}-${p(n.getUTCDate())} ${p(n.getUTCHours())}:${p(n.getUTCMinutes())}:${p(n.getUTCSeconds())}`;
}
function buildUrl(path, capture) {
  const params = {};
  Object.keys(capture.paramsRaw || {}).forEach(k => {
    if (k !== 'sign' && k !== 'signDate') params[k] = capture.paramsRaw[k];
  });
  params.signDate = utcSignDate();
  const base = Object.keys(params).sort().map(k => `${k}=${params[k]}`).join('&');
  params.sign = md5(base + SECRET);
  const qs = Object.keys(params).map(k => `${k}=${encodeURIComponent(params[k])}`).join('&');
  return `https://api.pingmeapp.net/app/${path}?${qs}`;
}
function buildHeaders(capture) {
  const headers = {};
  Object.keys(capture.headers || {}).forEach(k => {
    const lk = k.toLowerCase();
    if (lk === 'content-length' || k.startsWith(':')) return;
    headers[k] = capture.headers[k];
  });
  headers['Host'] = 'api.pingmeapp.net';
  if (!headers['Accept'] && !headers['accept']) headers['Accept'] = 'application/json';
  return headers;
}
// 标准 MD5（ASCII 输入，与原脚本一致）
function md5(string) {
  const rl = (v, s) => (v << s) | (v >>> (32 - s));
  const add = (x, y) => {
    const l = (x & 0x3fffffff) + (y & 0x3fffffff);
    if ((x & 0x40000000) & (y & 0x40000000)) return l ^ 0x80000000 ^ (x & 0x80000000) ^ (y & 0x80000000);
    if ((x & 0x40000000) | (y & 0x40000000)) {
      return (l & 0x40000000) ? (l ^ 0xc0000000 ^ (x & 0x80000000) ^ (y & 0x80000000))
                              : (l ^ 0x40000000 ^ (x & 0x80000000) ^ (y & 0x80000000));
    }
    return l ^ (x & 0x80000000) ^ (y & 0x80000000);
  };
  const F = (x, y, z) => (x & y) | (~x & z), G = (x, y, z) => (x & z) | (y & ~z);
  const H = (x, y, z) => x ^ y ^ z, I = (x, y, z) => y ^ (x | ~z);
  const FF = (a, b, c, d, x, s, ac) => add(rl(add(add(a, F(b, c, d)), add(x, ac)), s), b);
  const GG = (a, b, c, d, x, s, ac) => add(rl(add(add(a, G(b, c, d)), add(x, ac)), s), b);
  const HH = (a, b, c, d, x, s, ac) => add(rl(add(add(a, H(b, c, d)), add(x, ac)), s), b);
  const II = (a, b, c, d, x, s, ac) => add(rl(add(add(a, I(b, c, d)), add(x, ac)), s), b);
  const words = [];
  for (let i = 0; i < string.length; i++) words[i >> 2] = (words[i >> 2] || 0) | (string.charCodeAt(i) << ((i % 4) * 8));
  words[string.length >> 2] = (words[string.length >> 2] || 0) | (0x80 << ((string.length % 4) * 8));
  const total = (((string.length + 8) >> 6) + 1) * 16;
  for (let i = words.length; i < total; i++) words[i] = words[i] || 0;
  words[total - 2] = string.length << 3;
  let a = 0x67452301, b = 0xefcdab89, c = 0x98badcfe, d = 0x10325476;
  for (let k = 0; k < total; k += 16) {
    const AA = a, BB = b, CC = c, DD = d;
    a = FF(a,b,c,d,words[k],7,0xd76aa478); d = FF(d,a,b,c,words[k+1],12,0xe8c7b756); c = FF(c,d,a,b,words[k+2],17,0x242070db); b = FF(b,c,d,a,words[k+3],22,0xc1bdceee);
    a = FF(a,b,c,d,words[k+4],7,0xf57c0faf); d = FF(d,a,b,c,words[k+5],12,0x4787c62a); c = FF(c,d,a,b,words[k+6],17,0xa8304613); b = FF(b,c,d,a,words[k+7],22,0xfd469501);
    a = FF(a,b,c,d,words[k+8],7,0x698098d8); d = FF(d,a,b,c,words[k+9],12,0x8b44f7af); c = FF(c,d,a,b,words[k+10],17,0xffff5bb1); b = FF(b,c,d,a,words[k+11],22,0x895cd7be);
    a = FF(a,b,c,d,words[k+12],7,0x6b901122); d = FF(d,a,b,c,words[k+13],12,0xfd987193); c = FF(c,d,a,b,words[k+14],17,0xa679438e); b = FF(b,c,d,a,words[k+15],22,0x49b40821);
    a = GG(a,b,c,d,words[k+1],5,0xf61e2562); d = GG(d,a,b,c,words[k+6],9,0xc040b340); c = GG(c,d,a,b,words[k+11],14,0x265e5a51); b = GG(b,c,d,a,words[k],20,0xe9b6c7aa);
    a = GG(a,b,c,d,words[k+5],5,0xd62f105d); d = GG(d,a,b,c,words[k+10],9,0x02441453); c = GG(c,d,a,b,words[k+15],14,0xd8a1e681); b = GG(b,c,d,a,words[k+4],20,0xe7d3fbc8);
    a = GG(a,b,c,d,words[k+9],5,0x21e1cde6); d = GG(d,a,b,c,words[k+14],9,0xc33707d6); c = GG(c,d,a,b,words[k+3],14,0xf4d50d87); b = GG(b,c,d,a,words[k+8],20,0x455a14ed);
    a = GG(a,b,c,d,words[k+13],5,0xa9e3e905); d = GG(d,a,b,c,words[k+2],9,0xfcefa3f8); c = GG(c,d,a,b,words[k+7],14,0x676f02d9); b = GG(b,c,d,a,words[k+12],20,0x8d2a4c8a);
    a = HH(a,b,c,d,words[k+5],4,0xfffa3942); d = HH(d,a,b,c,words[k+8],11,0x8771f681); c = HH(c,d,a,b,words[k+11],16,0x6d9d6122); b = HH(b,c,d,a,words[k+14],23,0xfde5380c);
    a = HH(a,b,c,d,words[k+1],4,0xa4beea44); d = HH(d,a,b,c,words[k+4],11,0x4bdecfa9); c = HH(c,d,a,b,words[k+7],16,0xf6bb4b60); b = HH(b,c,d,a,words[k+10],23,0xbebfbc70);
    a = HH(a,b,c,d,words[k+13],4,0x289b7ec6); d = HH(d,a,b,c,words[k+0],11,0xeaa127fa); c = HH(c,d,a,b,words[k+3],16,0xd4ef3085); b = HH(b,c,d,a,words[k+6],23,0x04881d05);
    a = HH(a,b,c,d,words[k+9],4,0xd9d4d039); d = HH(d,a,b,c,words[k+12],11,0xe6db99e5); c = HH(c,d,a,b,words[k+15],16,0x1fa27cf8); b = HH(b,c,d,a,words[k+2],23,0xc4ac5665);
    a = II(a,b,c,d,words[k],6,0xf4292244); d = II(d,a,b,c,words[k+7],10,0x432aff97); c = II(c,d,a,b,words[k+14],15,0xab9423a7); b = II(b,c,d,a,words[k+5],21,0xfc93a039);
    a = II(a,b,c,d,words[k+12],6,0x655b59c3); d = II(d,a,b,c,words[k+3],10,0x8f0ccc92); c = II(c,d,a,b,words[k+10],15,0xffeff47d); b = II(b,c,d,a,words[k+1],21,0x85845dd1);
    a = II(a,b,c,d,words[k+8],6,0x6fa87e4f); d = II(d,a,b,c,words[k+15],10,0xfe2ce6e0); c = II(c,d,a,b,words[k+6],15,0xa3014314); b = II(b,c,d,a,words[k+13],21,0x4e0811a1);
    a = II(a,b,c,d,words[k+4],6,0xf7537e82); d = II(d,a,b,c,words[k+11],10,0xbd3af235); c = II(c,d,a,b,words[k+2],15,0x2ad7d2bb); b = II(b,c,d,a,words[k+9],21,0xeb86d391);
    a = add(a, AA); b = add(b, BB); c = add(c, CC); d = add(d, DD);
  }
  const hex = v => [0, 1, 2, 3].map(i => ('0' + ((v >> (i * 8)) & 255).toString(16)).slice(-2)).join('');
  return (hex(a) + hex(b) + hex(c) + hex(d)).toLowerCase();
}
