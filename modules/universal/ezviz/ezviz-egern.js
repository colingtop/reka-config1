// 萤石云抓参+提醒（Egern/松鼠原生 ctx）
// 无可靠公开签到接口：只抓疑似凭据存本机，定时只提醒，不发签到请求。
const KEY = 'ezviz_capture';
export default async function (ctx) {
  try {
    const name = (ctx.script && ctx.script.name) || '';
    if (!ctx.request || name.includes('提醒') || name.includes('自检')) {
      let saved = null;
      try { saved = JSON.parse(ctx.storage.get(KEY) || 'null'); } catch (e) {}
      if (!saved) await ctx.notify({ title: '萤石云签到', body: '还没抓到：开松鼠 VPN 打开萤石云进我的/任务页停留几秒' });
      else if (name.includes('自检') || new Date().getDay() === 1)
        await ctx.notify({ title: '萤石云签到', body: '凭据已抓（' + (saved.host || '') + '），签到接口待抓包确认' });
      return;
    }
    const h = ctx.request.headers || {};
    const picked = {};
    const keys = typeof h.keys === 'function' ? Array.from(h.keys()) : Object.keys(h);
    keys.forEach((k) => {
      if (/authorization|cookie|token|session|access/i.test(k)) {
        try { picked[k] = typeof h.get === 'function' ? h.get(k) : h[k]; } catch (e) {}
      }
    });
    const names = Object.keys(picked).filter((k) => picked[k]);
    if (!names.length) return;
    let host = '';
    try { host = new URL(ctx.request.url).host; } catch (e) {}
    let prev = null;
    try { prev = JSON.parse(ctx.storage.get(KEY) || 'null'); } catch (e) {}
    if (prev && prev.host === host && JSON.stringify(prev.headers) === JSON.stringify(picked)) return;
    ctx.storage.set(KEY, JSON.stringify({ host, time: Date.now(), headers: picked }));
    await ctx.notify({ title: '萤石云抓参', body: '已抓到疑似登录凭据\n' + host + ' · 字段 ' + names.join(', ') + '\n签到接口待抓包确认，凭据只存本机' });
  } catch (e) { console.log('[Ezviz] 失败'); }
}
