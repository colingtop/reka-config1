// WPS Cookie 抓取（Egern/松鼠原生版，鲸鲸重写，逻辑源自 MaYIHEI/paperclip wps.cookie.js）
// 抓参：http_request 匹配 personal-act.wps.cn page_info，从 Cookie 取 wps_sid，
//       调 account.wps.cn islogin 校验并取 uid，按 uid 去重存本机 ctx.storage 的 wps_accounts。
// 凭据只存手机本机，不进仓库、不经聊天；通知/日志只显掩码。
const LIST_KEY = 'wps_accounts';
export default async function (ctx) {
  try {
    if (ctx.script && ctx.script.name && ctx.script.name.includes('自检')) {
      let n = 0;
      try { n = (JSON.parse(ctx.storage.get(LIST_KEY) || '[]') || []).length; } catch (e) {}
      await ctx.notify({ title: 'WPS Cookie 自检', body: n ? `已存 ${n} 个账号` : '还没抓到：开松鼠 VPN 打开 WPS 进任务中心/福利中心停留1秒' });
      return;
    }
    if (!ctx.request) return;
    const h = ctx.request.headers || {};
    const getH = (n) => { try { return typeof h.get === 'function' ? h.get(n) : h[n]; } catch (e) { return ''; } };
    const cookie = getH('Cookie') || getH('cookie') || '';
    const m = cookie.match(/(?:^|;\s*)wps_sids?=([^;]+)/);
    if (!m) { console.log('[WPS] 请求头无 wps_sid，换活动页重试'); return; }
    const sid = m[1];
    let list = [];
    try { list = JSON.parse(ctx.storage.get(LIST_KEY) || '[]'); } catch (e) {}
    if (!Array.isArray(list)) list = [];
    if (list.some((a) => a && a.sid === sid)) { console.log('[WPS] wps_sid 未变，跳过'); return; }
    const ua = getH('User-Agent') || getH('user-agent') || '';
    const resp = await ctx.http.get('https://account.wps.cn/api/v3/islogin', {
      headers: { Cookie: `wps_sid=${sid}; wps_sids=${sid}`, 'User-Agent': ua }, timeout: 15000 });
    const j = resp.json();
    if (!j || j.result !== 'ok' || !j.userid) {
      await ctx.notify({ title: 'WPS Cookie', body: '抓到的登录态未登录/已失效，先在 WPS 登录再进活动页' });
      return;
    }
    const uid = String(j.userid);
    const i = list.findIndex((a) => a && a.uid === uid);
    if (i >= 0) list[i] = { uid, sid }; else list.push({ uid, sid });
    ctx.storage.set(LIST_KEY, JSON.stringify(list));
    ctx.storage.set('wps_ck', String(Date.now()));
    const mask = uid.length > 5 ? uid.slice(0, 3) + '***' + uid.slice(-2) : uid.slice(0, 1) + '***';
    await ctx.notify({ title: 'WPS', body: `WPS Cookie 获取成功\n账号:${mask}${i >= 0 ? '(已更新)' : '(新增)'}，已存 ${list.length} 个` });
  } catch (e) { console.log('[WPS] 抓取失败: ' + (e && e.message ? e.message : e)); }
}
