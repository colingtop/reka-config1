// 萤石云签到提醒（Surge/Loon/reka legacy cron）
// 无可靠公开签到接口：不联网、不重放、不报签到成功。无抓参才提醒，周一提醒待确认。
(function () {
  try {
    var saved = null;
    try { saved = JSON.parse($persistentStore.read('ezviz_capture') || 'null'); } catch (e) {}
    if (!saved) {
      $notification.post('萤石云签到', '还没抓到登录凭据', '开 VPN 打开萤石云 App 进我的/任务页停留几秒，收到抓参通知再说');
    } else if (new Date().getDay() === 1) {
      $notification.post('萤石云签到', '凭据已抓，签到接口待确认', '手动签到时抓包确认请求后才能做自动签到；凭据只存本机');
    }
  } catch (e) { console.log('[Ezviz] 提醒失败'); }
  $done({});
})();
