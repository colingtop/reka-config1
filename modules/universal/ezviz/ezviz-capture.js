// 萤石云抓参（Surge/Loon/reka legacy 格式）
// 公开源未找到可靠签到接口：只抓疑似登录凭据请求头存本机，不发签到请求、不编接口。
// 凭据只存手机本机 ezviz_capture，通知/日志不显明文。
(function () {
  try {
    var req = typeof $request !== 'undefined' ? $request : null;
    if (!req || !req.headers) { $done({}); return; }
    var picked = {};
    Object.keys(req.headers).forEach(function (k) {
      if (/authorization|cookie|token|session|access/i.test(k)) picked[k] = req.headers[k];
    });
    var names = Object.keys(picked);
    if (!names.length) { $done({}); return; }
    var host = '';
    try { host = req.url.split('/')[2] || ''; } catch (e) {}
    var prev = null;
    try { prev = JSON.parse($persistentStore.read('ezviz_capture') || 'null'); } catch (e) {}
    var same = prev && prev.host === host && JSON.stringify(prev.headers) === JSON.stringify(picked);
    if (!same) {
      $persistentStore.write(JSON.stringify({ host: host, time: Date.now(), headers: picked }), 'ezviz_capture');
      $notification.post('萤石云抓参', '已抓到疑似登录凭据', host + ' · 字段 ' + names.join(', ') + '\n签到接口待抓包确认，凭据只存本机');
    }
  } catch (e) { console.log('[Ezviz] 抓参失败'); }
  $done({});
})();
