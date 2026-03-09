import os

html_content = '''<!DOCTYPE html>
<html lang="ru" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta http-equiv="X-UA-Compatible" content="IE=edge">
  <!--[if !mso]><!-->
  <meta http-equiv="Content-Type" content="text/html; charset=UTF-8">
  <!--<![endif]-->
  <title>Твой приветственный бонус ждёт</title>

  <!-- ТЕМА: Твой старт уже готов — до 1 500 € ждут тебя -->
  <!-- PREHEADER: 100% на первый депозит + 150 фриспинов. Активируй за пару кликов. -->

  <!--[if mso]>
  <style type="text/css">
    body, table, td, p, h1, h2, h3, a { font-family: Arial, Helvetica, sans-serif !important; }
    table, td { mso-table-lspace: 0pt; mso-table-rspace: 0pt; }
  </style>
  <noscript>
    <xml>
      <o:OfficeDocumentSettings>
        <o:PixelsPerInch>96</o:PixelsPerInch>
      </o:OfficeDocumentSettings>
    </xml>
  </noscript>
  <![endif]-->

  <style type="text/css">
    /* Reset */
    body, table, td, a { -webkit-text-size-adjust: 100%; -ms-text-size-adjust: 100%; }
    img { border: 0; height: auto; line-height: 100%; outline: none; text-decoration: none; }
    body { margin: 0; padding: 0; width: 100% !important; height: 100% !important; background-color: #06050a; }

    /* Base */
    .email-wrapper { width: 100%; background-color: #06050a; }
    .email-container { max-width: 600px; margin: 0 auto; }

    /* Typography */
    .ff { font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; }
    .accent-gold { color: #ffd54f; }
    .accent-blue { color: #5ba8ff; }

    /* Mobile */
    @media screen and (max-width: 620px) {
      .email-container { width: 100% !important; }
      .mob-pad { padding-left: 16px !important; padding-right: 16px !important; }
      .bonus-col { display: block !important; width: 100% !important; padding: 10px 0 !important; border-left: none !important; border-right: none !important; }
      .bonus-col-mid { border-left: none !important; border-right: none !important; border-top: 1px solid rgba(255,255,255,0.05) !important; border-bottom: 1px solid rgba(255,255,255,0.05) !important; }
    }

    /* Dark mode overrides */
    @media (prefers-color-scheme: dark) {
      body, .email-wrapper { background-color: #06050a !important; }
    }
  </style>
</head>
<body style="margin: 0; padding: 0; background-color: #06050a;">

  <!-- Preheader -->
  <!--[if !mso]><!-->
  <div style="display: none; font-size: 1px; line-height: 1px; max-height: 0; max-width: 0; overflow: hidden;">
    100% на первый депозит + 150 фриспинов. Активируй за пару кликов.
    &#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;
  </div>
  <!--<![endif]-->

  <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" class="email-wrapper" style="background-color: #06050a;">
    <tr>
      <td align="center" style="padding: 0;">
        <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="600" class="email-container" style="max-width: 600px; margin: 0 auto; background-color: #06050a;">

          <!-- HEADER / LOGO -->
          <tr>
            <td style="padding: 30px 20px 20px 20px; text-align: center;">
              <!-- Logo placeholder 180x44 -->
              <img src="img/logo-1xbet-white.png" alt="1xBet" width="120" style="width: 120px; height: auto; display: inline-block; border: 0; opacity: 0.9;" />
            </td>
          </tr>

          <!-- HERO CARD (Banner + Headline + Main CTA) -->
          <tr>
            <td style="padding: 0 16px 16px 16px;" class="mob-pad">
              <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border-collapse: separate; border-radius: 24px; background-color: #0f0c1a; border: 1px solid rgba(255,255,255,0.04); box-shadow: 0 12px 40px rgba(0,0,0,0.6);">
                <tr>
                  <td style="padding: 24px;">
                    
                    <!-- HERO IMAGE (Placeholder) -->
                    <div style="border-radius: 16px; overflow: hidden; background-color: #16122e; text-align: center; border: 2px dashed rgba(240,201,64,0.3); margin-bottom: 24px;">
                      <!-- TODO: Заменить на баннер Итоги Года (Роберто Карлос + Баку + Макс выигрыш) -->
                      <div style="padding: 50px 16px;">
                        <div style="font-size: 36px; margin-bottom: 12px;">&#127942;</div>
                        <div style="font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 17px; font-weight: 700; color: #ffd54f; margin-bottom: 6px;">Баннер: Итоги года / Роберто Карлос</div>
                        <div style="font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 13px; color: #8a96b5; line-height: 1.4;">Акцент: Баку, эмоции от победы, максимальный выигрыш в гео</div>
                      </div>
                    </div>

                    <!-- CTA BUTTON IN HERO -->
                    <div style="text-align: center; margin-bottom: 32px;">
                      <!--[if mso]>
                      <v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" href="#DEPOSIT_LINK" style="height:58px;v-text-anchor:middle;width:100%;" arcsize="20%" fillcolor="#f0c940" strokecolor="#e8a910" strokeweight="0">
                        <w:anchorlock/>
                        <center style="color:#0a0e27;font-family:Arial,sans-serif;font-size:18px;font-weight:bold;">Начать прямо сейчас</center>
                      </v:roundrect>
                      <![endif]-->
                      <!--[if !mso]><!-->
                      <a href="#DEPOSIT_LINK" style="display: block; background-image: linear-gradient(135deg, #ffd54f 0%, #e8a910 100%); background-color: #f0c940; color: #0a0e27; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 18px; font-weight: 700; text-decoration: none; padding: 18px 20px; border-radius: 14px; text-align: center; box-shadow: 0 4px 16px rgba(240,201,64,0.25);">
                        Начать прямо сейчас
                      </a>
                      <!--<![endif]-->
                    </div>

                    <!-- BADGE -->
                    <div style="text-align: center; margin-bottom: 16px;">
                      <span style="display: inline-block; background-color: #1a1626; border: 1px solid rgba(255,213,79,0.2); border-radius: 20px; padding: 6px 16px; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 11px; font-weight: 700; color: #ffd54f; letter-spacing: 1px; text-transform: uppercase;">
                        &#9733;&nbsp; приветственный бонус
                      </span>
                    </div>

                    <!-- HEADLINE -->
                    <h1 style="margin: 0 0 12px 0; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 30px; font-weight: 800; line-height: 1.15; color: #ffffff; letter-spacing: -0.5px; text-align: center;">
                      <span style="color: #ffd54f;">Баку</span>, твой выигрыш<br>начинается здесь
                    </h1>

                    <!-- SUBTEXT -->
                    <p style="margin: 0 auto; max-width: 400px; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 15px; font-weight: 400; line-height: 1.6; color: #a8b4d0; text-align: center;">
                      Мы подготовили максимальный бонус для отличного старта.<br>Почувствуй настоящие эмоции от победы — просто начни!
                    </p>

                  </td>
                </tr>
              </table>
            </td>
          </tr>

          <!-- CASINO BONUS CARD -->
          <tr>
            <td style="padding: 0 16px 12px 16px;" class="mob-pad">
              <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border-collapse: separate; border-radius: 18px; background-color: #0f0c1a; border: 1px solid rgba(255,255,255,0.03);">
                <tr>
                  <td style="padding: 24px;">
                    <div style="text-align: center; margin-bottom: 16px; font-size: 12px; font-weight: 700; color: #ffd54f; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; text-transform: uppercase; letter-spacing: 1px;">&#127920; Для Казино</div>
                    <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%">
                      <tr>
                        <!-- Bonus % -->
                        <td width="33%" align="center" valign="top" style="padding: 0 4px;" class="bonus-col">
                          <div style="margin-bottom: 6px; font-size: 11px; font-weight: 600; color: #7a86a8; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; text-transform: uppercase; letter-spacing: 0.5px;">Бонус</div>
                          <div style="font-size: 34px; font-weight: 800; color: #ffd54f; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; line-height: 1;">100<span style="font-size: 20px; font-weight: 700;">%</span></div>
                        </td>

                        <!-- Max amount -->
                        <td width="34%" align="center" valign="top" style="padding: 0 4px; border-left: 1px solid rgba(255,255,255,0.05); border-right: 1px solid rgba(255,255,255,0.05);" class="bonus-col-mid">
                          <div style="margin-bottom: 6px; font-size: 11px; font-weight: 600; color: #7a86a8; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; text-transform: uppercase; letter-spacing: 0.5px;">Максимум</div>
                          <div style="font-size: 34px; font-weight: 800; color: #ffffff; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; line-height: 1;">1500<span style="font-size: 20px; font-weight: 600;">&euro;</span></div>
                        </td>

                        <!-- Free spins -->
                        <td width="33%" align="center" valign="top" style="padding: 0 4px;" class="bonus-col">
                          <div style="margin-bottom: 6px; font-size: 11px; font-weight: 600; color: #7a86a8; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; text-transform: uppercase; letter-spacing: 0.5px;">Фриспины</div>
                          <div style="font-size: 34px; font-weight: 800; color: #5ba8ff; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; line-height: 1;">150</div>
                        </td>
                      </tr>
                    </table>
                  </td>
                </tr>
              </table>
            </td>
          </tr>

          <!-- SPORT BONUS CARD -->
          <tr>
            <td style="padding: 0 16px 32px 16px;" class="mob-pad">
              <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border-collapse: separate; border-radius: 18px; background-color: #0f0c1a; border: 1px solid rgba(255,255,255,0.03);">
                <tr>
                  <td style="padding: 24px;">
                    <div style="text-align: center; margin-bottom: 16px; font-size: 12px; font-weight: 700; color: #4ddc8c; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; text-transform: uppercase; letter-spacing: 1px;">&#9917; Для Спорта</div>
                    <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%">
                      <tr>
                        <!-- Bonus % -->
                        <td width="50%" align="center" valign="top" style="padding: 0 4px;" class="bonus-col">
                          <div style="margin-bottom: 6px; font-size: 11px; font-weight: 600; color: #7a86a8; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; text-transform: uppercase; letter-spacing: 0.5px;">Бонус</div>
                          <div style="font-size: 34px; font-weight: 800; color: #4ddc8c; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; line-height: 1;">100<span style="font-size: 20px; font-weight: 700;">%</span></div>
                        </td>

                        <!-- Max amount -->
                        <td width="50%" align="center" valign="top" style="padding: 0 4px; border-left: 1px solid rgba(255,255,255,0.05);" class="bonus-col-mid">
                          <div style="margin-bottom: 6px; font-size: 11px; font-weight: 600; color: #7a86a8; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; text-transform: uppercase; letter-spacing: 0.5px;">Максимум</div>
                          <div style="font-size: 34px; font-weight: 800; color: #ffffff; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; line-height: 1;">100<span style="font-size: 20px; font-weight: 600;">&euro;</span></div>
                        </td>
                      </tr>
                    </table>
                  </td>
                </tr>
              </table>
            </td>
          </tr>

          <!-- HOW IT WORKS TITLE -->
          <tr>
            <td style="padding: 0 16px 16px 16px; text-align: center;" class="mob-pad">
              <h2 style="margin: 0; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 22px; font-weight: 700; color: #ffffff;">Как это работает</h2>
            </td>
          </tr>

          <!-- STEP 1 CARD -->
          <tr>
            <td style="padding: 0 16px 8px 16px;" class="mob-pad">
              <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border-collapse: separate; border-radius: 16px; background-color: #0f0c1a; border: 1px solid rgba(255,255,255,0.03);">
                <tr>
                  <td style="padding: 18px 24px;">
                    <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%">
                      <tr>
                        <td width="44" valign="middle">
                          <div style="width: 38px; height: 38px; border-radius: 12px; background-color: #14112e; border: 1px solid rgba(91,168,255,0.15); text-align: center; line-height: 38px; font-family: Arial, sans-serif; font-size: 15px; font-weight: 700; color: #5ba8ff;">1</div>
                        </td>
                        <td valign="middle" style="padding-left: 16px;">
                          <div style="font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 16px; font-weight: 600; color: #ffffff; margin-bottom: 3px;">Войди в аккаунт</div>
                          <div style="font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 13px; color: #6a7494;">Ты уже зарегистрирован — просто авторизуйся</div>
                        </td>
                      </tr>
                    </table>
                  </td>
                </tr>
              </table>
            </td>
          </tr>

          <!-- STEP 2 CARD -->
          <tr>
            <td style="padding: 0 16px 8px 16px;" class="mob-pad">
              <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border-collapse: separate; border-radius: 16px; background-color: #0f0c1a; border: 1px solid rgba(255,255,255,0.03);">
                <tr>
                  <td style="padding: 18px 24px;">
                    <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%">
                      <tr>
                        <td width="44" valign="middle">
                          <div style="width: 38px; height: 38px; border-radius: 12px; background-color: #181426; border: 1px solid rgba(255,213,79,0.15); text-align: center; line-height: 38px; font-family: Arial, sans-serif; font-size: 15px; font-weight: 700; color: #ffd54f;">2</div>
                        </td>
                        <td valign="middle" style="padding-left: 16px;">
                          <div style="font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 16px; font-weight: 600; color: #ffffff; margin-bottom: 3px;">Сделай первый депозит</div>
                          <div style="font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 13px; color: #6a7494;">Выбери удобный способ оплаты и сумму</div>
                        </td>
                      </tr>
                    </table>
                  </td>
                </tr>
              </table>
            </td>
          </tr>

          <!-- STEP 3 CARD -->
          <tr>
            <td style="padding: 0 16px 32px 16px;" class="mob-pad">
              <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border-collapse: separate; border-radius: 16px; background-color: #0f0c1a; border: 1px solid rgba(255,255,255,0.03);">
                <tr>
                  <td style="padding: 18px 24px;">
                    <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%">
                      <tr>
                        <td width="44" valign="middle">
                          <div style="width: 38px; height: 38px; border-radius: 12px; background-color: #0c1822; border: 1px solid rgba(77,220,140,0.15); text-align: center; line-height: 38px; font-family: Arial, sans-serif; font-size: 15px; font-weight: 700; color: #4ddc8c;">3</div>
                        </td>
                        <td valign="middle" style="padding-left: 16px;">
                          <div style="font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 16px; font-weight: 600; color: #ffffff; margin-bottom: 3px;">Получи бонус автоматически</div>
                          <div style="font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 13px; color: #6a7494;">Бонус + фриспины начисляются мгновенно</div>
                        </td>
                      </tr>
                    </table>
                  </td>
                </tr>
              </table>
            </td>
          </tr>

          <!-- URGENCY TIMER CARD -->
          <tr>
            <td style="padding: 0 16px 24px 16px;" class="mob-pad">
              <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border-collapse: separate; border-radius: 20px; background-color: #0f0c1a; border: 1px solid rgba(255,255,255,0.03);">
                <tr>
                  <td style="padding: 32px 24px; text-align: center;">
                    
                    <!-- Urgency timer badge -->
                    <div style="margin-bottom: 16px;">
                      <span style="display: inline-block; background-color: rgba(255,68,68,0.08); border: 1px solid rgba(255,68,68,0.25); border-radius: 8px; padding: 8px 16px; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 13px; font-weight: 700; color: #ff5555;">
                        &#9200; Осталось 23:59:48 — предложение сгорает
                      </span>
                    </div>

                    <!-- Live counter -->
                    <div style="font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 14px; color: #6a7494; margin-bottom: 24px;">
                      &#128101; <strong style="color: #ffd54f;">847 игроков</strong> уже активировали бонус сегодня
                    </div>

                    <!-- CTA -->
                    <div style="margin-bottom: 16px;">
                      <!--[if mso]>
                      <v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" href="#DEPOSIT_LINK" style="height:58px;v-text-anchor:middle;width:100%;" arcsize="20%" fillcolor="#f0c940" strokecolor="#e8a910" strokeweight="0">
                        <w:anchorlock/>
                        <center style="color:#0a0e27;font-family:Arial,sans-serif;font-size:18px;font-weight:bold;">&#128293; Получить до 1 500 &euro;</center>
                      </v:roundrect>
                      <![endif]-->
                      <!--[if !mso]><!-->
                      <a href="#DEPOSIT_LINK" style="display: block; background-image: linear-gradient(135deg, #ffd54f 0%, #e8a910 100%); background-color: #f0c940; color: #0a0e27; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 18px; font-weight: 700; text-decoration: none; padding: 18px 20px; border-radius: 14px; text-align: center; box-shadow: 0 4px 16px rgba(240,201,64,0.25);">
                        &#128293; Получить до 1 500 &euro;
                      </a>
                      <!--<![endif]-->
                    </div>
                    
                    <div style="font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 12px; color: #5a6585;">
                      Мгновенное начисление &middot; Без скрытых условий
                    </div>

                  </td>
                </tr>
              </table>
            </td>
          </tr>

          <!-- TRUST BAR (No card, inline text) -->
          <tr>
            <td style="padding: 0 16px 36px 16px; text-align: center;" class="mob-pad">
              <div style="font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 12px; color: #4a5470;">
                &#128274; Безопасные платежи &nbsp;&middot;&nbsp; &#9889; Быстрый вывод &nbsp;&middot;&nbsp; &#127920; 10 000+ игр
              </div>
            </td>
          </tr>

          <!-- FOOTER -->
          <tr>
            <td style="padding: 24px 20px; text-align: center; border-top: 1px solid rgba(255,255,255,0.03);" class="mob-pad">
              <div style="margin-bottom: 16px;">
                <img src="img/logo-1xbet-white-sm.png" alt="1xBet" width="80" style="width: 80px; height: auto; display: inline-block; border: 0; opacity: 0.3;" />
              </div>
              <div style="margin-bottom: 20px;">
                <a href="#TELEGRAM_LINK" style="text-decoration: none; margin: 0 5px; display: inline-block; opacity: 0.5;"><img src="img/icon-telegram.svg" alt="Telegram" width="36" height="36" style="width: 36px; height: 36px; border: 0; display: inline-block;" /></a>
                <a href="#INSTAGRAM_LINK" style="text-decoration: none; margin: 0 5px; display: inline-block; opacity: 0.5;"><img src="img/icon-instagram.svg" alt="Instagram" width="36" height="36" style="width: 36px; height: 36px; border: 0; display: inline-block;" /></a>
                <a href="#X_LINK" style="text-decoration: none; margin: 0 5px; display: inline-block; opacity: 0.5;"><img src="img/icon-x.svg" alt="X" width="36" height="36" style="width: 36px; height: 36px; border: 0; display: inline-block;" /></a>
              </div>
              <p style="font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 11px; color: #3d4a68; margin: 0 0 10px 0; line-height: 1.5;">
                Это письмо отправлено, потому что вы зарегистрировались на платформе.
              </p>
              <p style="font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 11px; margin: 0; line-height: 1.5;">
                <a href="#UNSUBSCRIBE" style="color: #3d4a68; text-decoration: underline;">Отписаться</a>
                <span style="color: #2a3254;">&nbsp;&nbsp;&middot;&nbsp;&nbsp;</span>
                <a href="#SUPPORT" style="color: #3d4a68; text-decoration: underline;">Поддержка</a>
              </p>
            </td>
          </tr>

        </table>
      </td>
    </tr>
  </table>

</body>
</html>
'''

with open('segment-1-welcome-bonus.html', 'w', encoding='utf-8') as f:
    f.write(html_content)
