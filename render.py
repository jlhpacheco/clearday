"""Dyslexia-friendly rendering. IDA + WCAG 2.2 AA rules in CSS:
cream background #FFF6D6, dark text #20242E (not pure black on white),
Arial/Verdana, body 21-22px, headings 24-32px, line-height 1.7,
letter-spacing .04em, left aligned, bold only, color+label+shape per box.
Layout polish modeled on Solvia (Jose Luis's other app): brand top bar,
hero headline with one accent line, numbered path card, rounded cards,
pill badges. The accessibility rules above never change - only the polish.
Reader choice: tint + text size are client-side buttons (IDA/WCAG: let the
reader choose their own background color).
"""
# ---------------------------------------------------------------------------
# Smooth language switch (Nov 28): pressing EN / ES / VI changes the words
# where the reader stands - no reload, no jump, typed words never touched -
# and sets the cdlang cookie so the server remembers the choice.
# Home form: the displayed subset of STRINGS ships as a JS object and the
# radio handler swaps tagged texts in place (see render_form).
# Clear page / reply draft / inbox / quiet pages (why / proof / bulk
# form / follow-ups): a button row swaps the page's region with the
# same page fetched in the new language, through one shared helper
# (cdFetchSwap in _LANG_FETCH_JS). The reply-draft swap is frame-only:
# the reader's edited body is carried out and put back byte for byte.
# The story dialog swaps too: its strings and note HTML ride in the
# form's embedded dict, and on the inbox page the whole story region
# (#storycard) swaps along with the inbox region.
# ---------------------------------------------------------------------------
import json
import html
from clearday import localized_date_label
def esc(x):
    return html.escape(str(x))

STRINGS = {
    "en": {"tagline": "Long message in. <b>1 clear page out.</b>", "language": "Language", "swap_failed": "Couldn't switch languages. Please try again.", "lang_help_q": "How do the language buttons work?", "lang_help": "Pick EN, ES, or VI to read the clear page and write your reply in that language — when you send, your reply goes back in the language the email came in.",
           "from": "From", "subject": "Subject", "paste": "Paste the long message", "button": "Make it clear",
           "demo_warn": "Public demo — please paste sample text only, not real email.",
           "see_followups": "See follow-ups I remember",
           "demo_page": "Demo page — made from text pasted by a visitor.",
           "what": "WHAT THIS IS", "do": "YOU MUST DO", "facts": "KEY FACTS", "dates": "DATES + NUMBERS",
           "no_dates": "No dates found", "risk": "IF YOU DO NOTHING", "risk_none": "No deadline or danger found in this message.", "steps": "Steps", "source": "Source",
           "ai_live": "AI: live model response", "ai_rules": "Rules: instant answer — no model used",
           "hero1": "Long message in", "hero2": "one clear page out!",
           "hero_sub": "Built for people with dyslexia.",
           "path_title": "Your path to a clear page", "path_sub": "Three steps. No guesswork.",
           "step1": "Paste the long message", "step2": "Press the button", "step3": "Read one clear page — same order, every time",
           "brand_pill": "Built for dyslexic readers", "brand_sub": "A clearer way to read",
           "nav_clear": "Clear page", "nav_followups": "Follow-ups", "nav_proof": "Connector proof",
           "nav_inbox": "Inbox", "nav_why": "Why the cream page?",
           "nav_bulk": "Bulk clear", "bulk_title": "CLEAR THE WHOLE INBOX", "bulk_intro": "One press clears every email waiting in the demo inbox. You get one page: everything you must do first, then one short line for each email.",
           "bulk_btn": "Clear the whole inbox", "bulk_waiting": "emails waiting", "bulk_waiting_one": "email waiting", "bulk_cleared": "emails cleared", "bulk_cleared_one": "email cleared", "bulk_all": "EVERYTHING YOU MUST DO",
           "bulk_from": "from", "bulk_empty": "The inbox is empty. Nothing to clear.", "bulk_down": "The inbox is resting. Try again in a moment.",
           "bulk_cap": "Bulk clear takes up to 10 emails at a time. It can take a minute - the AI reads each one.", "bulk_open": "Open the clear page",
           "bulk_skip_own": "of your own replies, skipped", "bulk_skip_dupe": "already waiting as follow-ups, skipped", "bulk_failed": "could not be read",
           "proof_title": "CONNECTOR PROOF", "proof_sub": "Every number on this page was fetched live, the moment you opened it. Nothing here is typed in by hand.",
           "proof_checked": "Checked at", "proof_live": "LIVE - working now", "proof_down": "DOWN",
           "proof_source": "Source", "proof_ms": "answered in", "proof_ask": "We asked the model", "proof_said": "The model answered",
           "t_repos": "Public repos", "t_rate": "API calls left", "t_commit": "Newest commit", "t_models": "Models this account can use", "t_tokens": "Tokens in the test call", "t_speed": "Test call took",
           "r_account": "Account", "r_updated": "Repo last updated", "r_model": "Our model", "r_onlist": "On the list", "r_callid": "Call ID",
           "proof_note": "No typed-in numbers. If a connector is down, this page says DOWN and shows the real error. It never invents a number.",
 "inbox_title": "THE INBOX - the before picture",
           "thinking": "AI is thinking - reading your message...",
           "reply_title": "REPLY", "reply_next": "Click Draft a reply after reading the email.", "reply_btn": "Draft a reply", "reply_btn_draft": "Draft a reply",
           "reply_note": "First you read the draft, and then, you approve it by pressing the send button.",
           "reply_draft_only": "You read the draft first. Nothing is sent until you press Send.",
           "reply_sent_title": "REPLY SENT", "raw_close": "Close - back to my story", "see_line": "See for yourself", "fresh_step1": "A brand-new email from Maria is on its way to you...", "fresh_step2": "It just landed in the raw inbox. This is what I see:", "story_btn": "Read my story", "see_email": "See the email", "raw_close_plain": "Close", "story_close": "Close", "raw_dialog_title": "The raw inbox - this is what I see", "found_addr": "Good news - we found the real address in the raw inbox:", "sent_see": "Your email was sent and landed in Mailpit, right next to Maria's email to you. Go see both:", "sent_failed": "Your reply was NOT sent. Please go back and press Send again.", "sent_both": "See both emails in Mailpit", "sent_mailpit": "Open Mailpit", "reply_draft_title": "YOUR REPLY DRAFT",
           "reply_to": "To", "reply_subject": "Subject", "followups_reply": "Reply",
           "send_btn": "Send this reply", "dont_send": "No - don't send it", "lang_en": "English", "lang_es": "Spanish", "lang_vi": "Vietnamese", "came_in": "This email came in {name}.", "goes_back": "When you press Send, your reply goes back in {name}.", "see_version": "See the {name} version first", "trans_title": "YOUR REPLY, READY TO SEND", "trans_note": "These are your words in {name}. This is exactly what will be sent.", "you_wrote": "You wrote", "sent_in": "Sent in {name}", "trans_failed": "The translation did not come back. Nothing was sent.", "trans_retry": "Press Send to try again.", "send_mine": "Send in my language instead", "draft_check": "Below, please read the proposed draft reply email generated for you. Please feel free to revise it and afterwards, approve it by pressing the dark blue Send this reply button. Thank you.", "edit_hint": "You can change any words in the box. Then press Send.", "no_send_here": "NO SEND BUTTON ON THIS PAGE", "no_send_why": "We have the words, but no real email address to send to - the raw inbox is empty. Go to the clear page and press Mailpit: a fresh email from Maria lands there. Then draft the reply again, and the Send button will be here.",
           "inbox_line": "This is a real inbox (Mailpit). Real email arrives here and sits in small, dense text - hard to read. That is the problem ClearDay fixes.",
           "inbox_clear": "Make it clear", "inbox_empty": "The inbox is empty.",
           "inbox_seed": "Send the sample email into this inbox",
           "inbox_down": "The inbox is resting right now. The paste form still works.",
           "inbox_raw": "See the raw inbox (Mailpit)",
           "inbox_raw_note": "Before you judge this app, please take a moment to experience what it is like to be dyslexic.\nAn email like the one below, which is long, tangled up, and in small dense gray text - can take me three tries reading before it gives up its meaning to me.\nSee for yourself [[MAILPIT]]. That is why I created ClearDay, so I can help folks like me and be thankful this Thanksgiving to give something back to the world. :)",
           "sample_title": "Fastest way to test", "sample_btn": "Load the sample email",
           "sample_line": "No email handy? One press fills the form below with a real sample board email. You see it first — then press Make it clear.",
           "sample_loaded": "Sample loaded in the form — read it, then press Make it clear.",
           "trust1": "Dates copied exactly — never invented", "trust2": "Same order, every time",
           "trust3": "Cream page + big type — the research, not fashion",
           "why_title": "Why the cream page? For judges",
           "why1": "Cream, not white — warm backgrounds tested best for dyslexic readers; pure white glares (Rello & Baeza-Yates)",
           "why2": "Arial, bold, no italics — eye-tracking, 48 dyslexic readers: italics were the slowest (ACM ASSETS 2013)",
           "why3": "Wide letter spacing — reading errors cut in half in 74 dyslexic children (PNAS 2012)",
           "why4": "Short lines, one column — 27% faster reading, backward eye jumps cut by more than half (Harvard–Smithsonian, 2013)",
           "why5": "Color never works alone — every box has a big label + a shape (WCAG 2.2 AA)",
           "another": "Untangle another one", "back_clear": "Back to the clear page", "followups": "Follow-ups",
           "followups_title": "Follow-ups I remember",
           "demo_entries": "Demo entries — made from sample text pasted by visitors.",
           "no_followups": "No follow-ups waiting.", "nudge": "no reply yet — I will nudge"},
    "es": {"tagline": "Mensaje largo entra. <b>Una página clara sale.</b>", "language": "Idioma", "swap_failed": "No se pudo cambiar el idioma. Inténtalo de nuevo.", "lang_help_q": "¿Cómo funcionan los botones de idioma?", "lang_help": "Elige EN, ES o VI para leer la página clara y escribir tu respuesta en ese idioma — al enviar, tu respuesta vuelve en el idioma en que llegó el correo.",
           "from": "De", "subject": "Asunto", "paste": "Pega el mensaje largo", "button": "Hazlo claro",
           "demo_warn": "Demostración pública: pega solo texto de ejemplo, no correo real.",
           "see_followups": "Ver los seguimientos que recuerdo",
           "demo_page": "Página de demostración: creada con el texto que pegó un visitante.",
           "what": "QUÉ ES ESTO", "do": "LO QUE DEBES HACER", "facts": "DATOS CLAVE", "dates": "FECHAS Y NÚMEROS",
           "no_dates": "No se encontraron fechas", "risk": "SI NO HACES NADA", "risk_none": "No se encontró fecha límite ni peligro en este mensaje.", "steps": "Pasos", "source": "Fuente",
           "ai_live": "IA: respuesta en vivo del modelo", "ai_rules": "Reglas: respuesta instantánea — sin modelo",
           "hero1": "Mensaje largo entra", "hero2": "una página clara sale!",
           "hero_sub": "Hecho para personas con dislexia.",
           "path_title": "Tu camino a una página clara", "path_sub": "Tres pasos. Sin adivinar.",
           "step1": "Pega el mensaje largo", "step2": "Pulsa el botón", "step3": "Lee una página clara — el mismo orden, siempre",
           "brand_pill": "Hecho para lectores con dislexia", "brand_sub": "Una forma más clara de leer",
           "nav_clear": "Página clara", "nav_followups": "Seguimientos", "nav_proof": "Prueba de conexión",
           "nav_inbox": "Bandeja", "nav_why": "¿Por qué la página crema?",
           "nav_bulk": "Limpiar todo", "bulk_title": "HAZ CLARA TODA LA BANDEJA", "bulk_intro": "Un toque hace claras todas las cartas de la bandeja. Recibes una página: primero todo lo que debes hacer, y luego una línea corta por cada carta.",
           "bulk_btn": "Hacer clara toda la bandeja", "bulk_waiting": "cartas esperando", "bulk_waiting_one": "carta esperando", "bulk_cleared": "cartas claras", "bulk_cleared_one": "carta clara", "bulk_all": "TODO LO QUE DEBES HACER",
           "bulk_from": "de", "bulk_empty": "La bandeja está vacía. Nada que limpiar.", "bulk_down": "La bandeja está descansando. Inténtalo en un momento.",
           "bulk_cap": "Se limpian hasta 10 cartas por vez. Puede tardar un minuto: la IA lee cada una.", "bulk_open": "Abrir la página clara",
           "bulk_skip_own": "respuestas tuyas, saltadas", "bulk_skip_dupe": "ya en seguimiento, saltadas", "bulk_failed": "no se pudieron leer",
           "proof_title": "PRUEBA DE CONEXIÓN", "proof_sub": "Cada número de esta página se obtuvo en vivo, en el momento en que la abriste. Nada aquí está escrito a mano.",
           "proof_checked": "Comprobado a las", "proof_live": "EN VIVO - funcionando ahora", "proof_down": "CAÍDO",
           "proof_source": "Fuente", "proof_ms": "respondió en", "proof_ask": "Le preguntamos al modelo", "proof_said": "El modelo respondió",
           "t_repos": "Repositorios públicos", "t_rate": "Llamadas API restantes", "t_commit": "Confirmación más reciente", "t_models": "Modelos que esta cuenta puede usar", "t_tokens": "Tokens en la llamada de prueba", "t_speed": "La llamada tardó",
           "r_account": "Cuenta", "r_updated": "Repositorio actualizado", "r_model": "Nuestro modelo", "r_onlist": "En la lista", "r_callid": "ID de la llamada",
           "proof_note": "Sin números escritos a mano. Si una conexión está caída, esta página dice CAÍDO y muestra el error real. Nunca inventa un número.",
 "inbox_title": "LA BANDEJA - la foto del antes",
           "thinking": "La IA está pensando - leyendo tu mensaje...",
           "reply_title": "RESPUESTA", "reply_next": "Presiona Redactar una respuesta después de leer el correo.", "reply_btn": "Redactar y enviar una respuesta", "reply_btn_draft": "Redactar una respuesta",
           "reply_note": "Primero lees el borrador, y luego, lo apruebas al presionar el botón Enviar.",
           "reply_draft_only": "Primero lees el borrador. Nada se envía hasta que presiones Enviar.",
           "reply_sent_title": "RESPUESTA ENVIADA", "raw_close": "Cerrar - volver a mi historia", "see_line": "Míralo por ti mismo", "fresh_step1": "Un correo nuevo de Maria viene en camino para ti...", "fresh_step2": "Acaba de llegar a la bandeja cruda. Esto es lo que yo veo:", "story_btn": "Lee mi historia", "see_email": "Ver el correo", "raw_close_plain": "Cerrar", "story_close": "Cerrar", "raw_dialog_title": "La bandeja sin procesar - esto es lo que yo veo", "found_addr": "Buenas noticias: encontramos la dirección real en la bandeja cruda:", "sent_see": "Tu correo fue enviado y llegó a Mailpit, junto al correo de Maria para ti. Ve a ver ambos:", "sent_failed": "Tu respuesta NO fue enviada. Vuelve y pulsa Enviar otra vez.", "sent_both": "Ver ambos correos en Mailpit", "sent_mailpit": "Abrir Mailpit", "reply_draft_title": "TU BORRADOR DE RESPUESTA",
           "reply_to": "Para", "reply_subject": "Asunto", "followups_reply": "Responder",
           "send_btn": "Enviar esta respuesta", "dont_send": "No - no lo envíes", "lang_en": "inglés", "lang_es": "español", "lang_vi": "vietnamita", "came_in": "Este correo llegó en {name}.", "goes_back": "Cuando presiones Enviar, tu respuesta volverá en {name}.", "see_version": "Ver primero la versión en {name}", "trans_title": "TU RESPUESTA, LISTA PARA ENVIAR", "trans_note": "Estas son tus palabras en {name}. Esto es exactamente lo que se enviará.", "you_wrote": "Tú escribiste", "sent_in": "Enviado en {name}", "trans_failed": "La traducción no llegó. No se envió nada.", "trans_retry": "Presiona Enviar para intentarlo de nuevo.", "send_mine": "Enviar en mi idioma", "draft_check": "Abajo, por favor lee el correo del borrador de respuesta propuesto, generado para ti. Siéntete libre de revisarlo y, después, apruébalo al presionar el botón azul oscuro Enviar esta respuesta. Gracias.", "edit_hint": "Puedes cambiar las palabras en el cuadro. Luego presiona Enviar.", "no_send_here": "EN ESTA PÁGINA NO HAY BOTÓN DE ENVIAR", "no_send_why": "Tenemos las palabras, pero no una dirección real a la que enviar: la bandeja cruda está vacía. Ve a la página clara y presiona Mailpit: un correo nuevo de Maria llega allí. Luego redacta la respuesta otra vez y el botón Enviar estará aquí.",
           "inbox_line": "Esta es una bandeja real (Mailpit). El correo real llega aquí y queda en texto pequeño y denso - difícil de leer. Ese es el problema que ClearDay resuelve.",
           "inbox_clear": "Hazlo claro", "inbox_empty": "La bandeja está vacía.",
           "inbox_seed": "Enviar el correo de ejemplo a esta bandeja",
           "inbox_down": "La bandeja está descansando ahora. El formulario para pegar sigue funcionando.",
           "inbox_raw": "Ver la bandeja sin procesar (Mailpit)",
           "inbox_raw_note": "Texto pequeño, denso y gris - no apto para dislexia. [[MAILPIT]] Se muestra a propósito: eso es lo que ClearDay reemplaza.",
           "sample_title": "La forma más rápida de probar", "sample_btn": "Cargar el correo de ejemplo",
           "sample_line": "¿Sin un correo a mano? Un botón llena el formulario con un correo real de ejemplo de la junta. Lo ves primero — luego pulsa Hazlo claro.",
           "sample_loaded": "Ejemplo cargado en el formulario — léelo y pulsa Hazlo claro.",
           "trust1": "Fechas copiadas exactas — nunca inventadas", "trust2": "El mismo orden, siempre",
           "trust3": "Página crema y letra grande — la investigación, no la moda",
           "why_title": "¿Por qué la página crema? Para los jueces",
           "why1": "Crema, no blanco — los fondos cálidos fueron los mejores para lectores con dislexia; el blanco puro deslumbra (Rello y Baeza-Yates)",
           "why2": "Arial, negrita, sin cursiva — seguimiento ocular en 48 lectores con dislexia: la cursiva fue lo más lento (ACM ASSETS 2013)",
           "why3": "Espaciado amplio entre letras — los errores de lectura se redujeron a la mitad en 74 niños con dislexia (PNAS 2012)",
           "why4": "Líneas cortas, una columna — lectura 27% más rápida y menos de la mitad de saltos hacia atrás (Harvard–Smithsonian, 2013)",
           "why5": "El color nunca actúa solo — cada caja tiene una etiqueta grande y una forma (WCAG 2.2 AA)",
           "another": "Desenreda otro mensaje", "back_clear": "Volver a la página clara", "followups": "Seguimientos",
           "followups_title": "Seguimientos que recuerdo",
           "demo_entries": "Entradas de demostración: creadas con texto de ejemplo pegado por visitantes.",
           "no_followups": "No hay seguimientos en espera.", "nudge": "sin respuesta aún — le recordaré a"},
    "vi": {"tagline": "Đưa vào tin nhắn dài. <b>Nhận lại một trang rõ ràng.</b>", "language": "Ngôn ngữ", "swap_failed": "Không đổi được ngôn ngữ. Vui lòng thử lại.", "lang_help_q": "Các nút ngôn ngữ hoạt động thế nào?", "lang_help": "Chọn EN, ES hoặc VI để đọc trang rõ ràng và viết trả lời bằng ngôn ngữ đó — khi gửi, thư trả lời của bạn sẽ trở lại bằng ngôn ngữ của email đã đến.",
           "from": "Người gửi", "subject": "Chủ đề", "paste": "Dán tin nhắn dài", "button": "Làm rõ",
           "demo_warn": "Bản demo công khai — chỉ dán văn bản mẫu, không dán email thật.",
           "see_followups": "Xem những việc tôi ghi nhớ",
           "demo_page": "Trang demo — được tạo từ văn bản do khách truy cập dán vào.",
           "what": "ĐÂY LÀ GÌ", "do": "VIỆC BẠN PHẢI LÀM", "facts": "THÔNG TIN CHÍNH", "dates": "NGÀY VÀ CON SỐ",
           "no_dates": "Không tìm thấy ngày nào", "risk": "NẾU BẠN KHÔNG LÀM GÌ", "risk_none": "Không tìm thấy hạn chót hay nguy hiểm nào trong tin nhắn này.", "steps": "Các bước", "source": "Nguồn",
           "ai_live": "AI: phản hồi trực tiếp từ mô hình", "ai_rules": "Quy tắc: trả lời ngay — không dùng mô hình",
           "hero1": "Đưa vào tin nhắn dài", "hero2": "nhận lại một trang rõ ràng!",
           "hero_sub": "Làm cho người mắc chứng khó đọc.",
           "path_title": "Đường tới một trang rõ ràng", "path_sub": "Ba bước. Không phải đoán.",
           "step1": "Dán tin nhắn dài", "step2": "Nhấn nút", "step3": "Đọc một trang rõ ràng — cùng thứ tự, mọi lần",
           "brand_pill": "Làm cho người đọc khó đọc", "brand_sub": "Cách đọc rõ ràng hơn",
           "nav_clear": "Trang rõ ràng", "nav_followups": "Việc cần theo dõi", "nav_proof": "Bằng chứng kết nối",
           "nav_inbox": "Hộp thư", "nav_why": "Vì sao trang màu kem?",
           "nav_bulk": "Làm rõ hết", "bulk_title": "LÀM RÕ CẢ HỘP THƯ", "bulk_intro": "Một lần nhấn làm rõ mọi thư đang chờ trong hộp thư. Bạn nhận một trang: trước hết là mọi việc phải làm, rồi mỗi thư một dòng ngắn.",
           "bulk_btn": "Làm rõ cả hộp thư", "bulk_waiting": "thư đang chờ", "bulk_waiting_one": "thư đang chờ", "bulk_cleared": "thư đã làm rõ", "bulk_cleared_one": "thư đã làm rõ", "bulk_all": "MỌI VIỆC BẠN PHẢI LÀM",
           "bulk_from": "từ", "bulk_empty": "Hộp thư trống. Không có gì để làm rõ.", "bulk_down": "Hộp thư đang nghỉ. Thử lại sau một lát.",
           "bulk_cap": "Mỗi lần làm rõ tối đa 10 thư. Có thể mất một phút — AI đọc từng thư.", "bulk_open": "Mở trang rõ ràng",
           "bulk_skip_own": "thư trả lời của bạn, đã bỏ qua", "bulk_skip_dupe": "đã có trong danh sách theo dõi, đã bỏ qua", "bulk_failed": "không đọc được",
           "proof_title": "BẰNG CHỨNG KẾT NỐI", "proof_sub": "Mọi con số trên trang này được lấy trực tiếp, ngay lúc bạn mở trang. Không có gì ở đây được gõ tay.",
           "proof_checked": "Kiểm tra lúc", "proof_live": "ĐANG HOẠT ĐỘNG", "proof_down": "KHÔNG HOẠT ĐỘNG",
           "proof_source": "Nguồn", "proof_ms": "trả lời trong", "proof_ask": "Chúng tôi đã hỏi mô hình", "proof_said": "Mô hình đã trả lời",
           "t_repos": "Kho công khai", "t_rate": "Lượt gọi API còn lại", "t_commit": "Commit mới nhất", "t_models": "Số mô hình tài khoản này dùng được", "t_tokens": "Token trong lần gọi thử", "t_speed": "Lần gọi thử mất",
           "r_account": "Tài khoản", "r_updated": "Kho cập nhật lần cuối", "r_model": "Mô hình của chúng tôi", "r_onlist": "Có trong danh sách", "r_callid": "ID lần gọi",
           "proof_note": "Không có con số gõ tay. Nếu một kết nối hỏng, trang này báo KHÔNG HOẠT ĐỘNG và hiện lỗi thật. Nó không bao giờ bịa ra con số.",
 "inbox_title": "HỘP THƯ - hình ảnh trước",
           "thinking": "AI đang suy nghĩ - đang đọc tin nhắn của bạn...",
           "reply_title": "TRẢ LỜI", "reply_next": "Nhấn Soạn thư trả lời sau khi đọc email.", "reply_btn": "Soạn và gửi trả lời", "reply_btn_draft": "Soạn thư trả lời",
           "reply_note": "Đầu tiên bạn đọc bản nháp, và sau đó, bạn duyệt nó bằng cách nhấn nút Gửi.",
           "reply_draft_only": "Bạn đọc bản nháp trước. Không có gì được gửi cho đến khi bạn nhấn Gửi.",
           "reply_sent_title": "ĐÃ GỬI TRẢ LỜI", "raw_close": "Đóng - quay lại câu chuyện của tôi", "see_line": "Hãy tự xem", "fresh_step1": "Một email hoàn toàn mới từ Maria đang trên đường đến với bạn...", "fresh_step2": "Nó vừa đến hộp thư thô. Đây là những gì tôi thấy:", "story_btn": "Đọc câu chuyện của tôi", "see_email": "Xem thư", "raw_close_plain": "Đóng", "story_close": "Đóng", "raw_dialog_title": "Hộp thư thô - đây là những gì tôi thấy", "found_addr": "Tin vui - chúng tôi tìm thấy địa chỉ thật trong hộp thư thô:", "sent_see": "Thư của bạn đã được gửi và đã đến Mailpit, ngay cạnh email của Maria gửi bạn. Hãy xem cả hai:", "sent_failed": "Thư trả lời của bạn CHƯA được gửi. Hãy quay lại và nhấn Gửi lần nữa.", "sent_both": "Xem cả hai email trong Mailpit", "sent_mailpit": "Mở Mailpit", "reply_draft_title": "BẢN NHÁP TRẢ LỜI CỦA BẠN",
           "reply_to": "Đến", "reply_subject": "Tiêu đề", "followups_reply": "Trả lời",
           "send_btn": "Gửi thư trả lời này", "dont_send": "Không - đừng gửi", "lang_en": "tiếng Anh", "lang_es": "tiếng Tây Ban Nha", "lang_vi": "tiếng Việt", "came_in": "Email này đến bằng {name}.", "goes_back": "Khi bạn nhấn Gửi, thư trả lời của bạn sẽ quay lại bằng {name}.", "see_version": "Xem bản {name} trước", "trans_title": "THƯ TRẢ LỜI CỦA BẠN, SẴN SÀNG GỬI", "trans_note": "Đây là lời của bạn bằng {name}. Đây là chính xác những gì sẽ được gửi.", "you_wrote": "Bạn đã viết", "sent_in": "Đã gửi bằng {name}", "trans_failed": "Bản dịch không đến được. Chưa gửi gì cả.", "trans_retry": "Nhấn Gửi để thử lại.", "send_mine": "Gửi bằng ngôn ngữ của tôi", "draft_check": "Bên dưới, xin hãy đọc email nháp trả lời được đề xuất, tạo ra cho bạn. Xin cứ tự nhiên sửa lại nó và sau đó, duyệt nó bằng cách nhấn nút Gửi thư trả lời này màu xanh đậm. Cảm ơn bạn.", "edit_hint": "Bạn có thể sửa bất kỳ từ nào trong khung. Rồi nhấn Gửi.", "no_send_here": "TRANG NÀY KHÔNG CÓ NÚT GỬI", "no_send_why": "Chúng ta có nội dung, nhưng không có địa chỉ email thật để gửi: hộp thư thô đang trống. Hãy vào trang rõ ràng và nhấn Mailpit: một email mới từ Maria sẽ đến đó. Rồi soạn thư trả lời lại, nút Gửi sẽ ở đây.",
           "inbox_line": "Đây là hộp thư thật (Mailpit). Email thật đến đây và nằm trong chữ nhỏ, dày - khó đọc. Đó là vấn đề ClearDay giải quyết.",
           "inbox_clear": "Làm rõ", "inbox_empty": "Hộp thư trống.",
           "inbox_seed": "Gửi email mẫu vào hộp thư này",
           "inbox_down": "Hộp thư đang nghỉ. Biểu mẫu dán vẫn hoạt động.",
           "inbox_raw": "Xem hộp thư thô (Mailpit)",
           "inbox_raw_note": "Chữ nhỏ, dày, xám - không thân thiện với chứng khó đọc. [[MAILPIT]] Cố ý hiển thị: đó là thứ ClearDay thay thế.",
           "sample_title": "Cách thử nhanh nhất", "sample_btn": "Nạp email mẫu",
           "sample_line": "Không có email sẵn? Một lần nhấn sẽ điền email mẫu thật của ban vào biểu mẫu bên dưới. Bạn xem trước — rồi nhấn Làm rõ.",
           "sample_loaded": "Đã nạp mẫu vào biểu mẫu — xem lại rồi nhấn Làm rõ.",
           "trust1": "Ngày tháng sao chép chính xác — không bao giờ bịa ra", "trust2": "Cùng thứ tự, mọi lần",
           "trust3": "Trang màu kem + chữ lớn — theo nghiên cứu, không theo thời trang",
           "why_title": "Vì sao trang màu kem? Dành cho giám khảo",
           "why1": "Màu kem, không phải trắng — nền ấm cho kết quả tốt nhất với người khó đọc; trắng tinh gây chói (Rello & Baeza-Yates)",
           "why2": "Arial, chữ đậm, không nghiêng — theo dõi mắt 48 người khó đọc: chữ nghiêng chậm nhất (ACM ASSETS 2013)",
           "why3": "Khoảng cách chữ rộng — lỗi đọc giảm một nửa ở 74 trẻ khó đọc (PNAS 2012)",
           "why4": "Dòng ngắn, một cột — đọc nhanh hơn 27%, số lần mắt nhảy ngược giảm hơn một nửa (Harvard–Smithsonian, 2013)",
           "why5": "Màu sắc không bao giờ đứng một mình — mỗi hộp có nhãn lớn + hình dạng (WCAG 2.2 AA)",
           "another": "Gỡ rối thêm một tin nữa", "back_clear": "Quay lại trang rõ ràng", "followups": "Việc cần theo dõi",
           "followups_title": "Những việc tôi ghi nhớ",
           "demo_entries": "Mục demo — được tạo từ văn bản mẫu do khách truy cập dán vào.",
           "no_followups": "Không có việc nào đang chờ.", "nudge": "chưa trả lời — tôi sẽ nhắc"},
}
def S(lang):
    return STRINGS.get(lang, STRINGS["en"])
CSS = """
body{font-family:Arial,Verdana,sans-serif;background:#FFF6D6;color:#20242E;font-size:21px;
line-height:1.7;letter-spacing:.04em;margin:0;padding:20px}
.wrap{max-width:760px;margin:0 auto}
h1{font-size:30px;line-height:1.3;margin:0}
.big{font-size:22px}
.topbar{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:10px}
.brand{display:flex;align-items:center;gap:12px}
.mark{width:52px;height:52px;border-radius:14px;background:#123A7A;color:#FFF6D6;
font-size:25px;font-weight:bold;display:flex;align-items:center;justify-content:center;gap:2px;
box-shadow:0 4px 0 rgba(32,36,46,.18)}
.mark span{color:#35C48D;font-size:17px}
.brandsub{font-size:16px;color:#4A5160;line-height:1.4}
.pill{display:inline-block;border:3px solid #20242E;background:#FFFDF4;border-radius:999px;
padding:6px 16px;font-weight:bold;font-size:20px}
.pill-ai{border-color:#1E7A34;background:#DFF5D8}
.hero{font-size:40px;line-height:1.25;font-weight:bold;margin:14px 0 6px}
.hero .accent{color:#0E7A5F}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin:12px 0}
.stat{background:#EFFAF4;border:3px solid #20242E;border-radius:16px;padding:14px 10px;text-align:center}
.stat .n{font-size:36px;font-weight:bold;line-height:1.15}
.stat .l{font-size:16px;margin-top:4px}
.prow{font-size:19px;margin-top:8px}
/* Long unbroken text (email addresses, links, IDs) must wrap inside
its box, never run off a phone screen: the two content containers
carry overflow-wrap:anywhere, which only bites when a line cannot
fit - text that fits renders exactly as before. */
.card{background:#FFFDF4;border:3px solid #20242E;border-radius:16px;padding:16px;margin-top:14px;box-shadow:0 4px 0 rgba(32,36,46,.12);overflow-wrap:anywhere}
.replycard{border:4px solid #0E7A5F;background:#EFFAF4}
.bigbtn{width:100%;font-size:25px;padding:18px 20px;margin-top:10px;cursor:pointer;box-shadow:0 4px 0 rgba(32,36,46,.12)}
.sendbtn{background:#123A7A;color:#FFF6D6;border:3px solid #123A7A;border-radius:12px}
.rawbtn{padding:2px 16px;font-size:20px;vertical-align:baseline}
.freshtrack{height:20px;border:3px solid #20242E;border-radius:10px;background:#FFF6D6;overflow:hidden;margin:8px 0 12px}
#freshfill{height:100%;width:0%;background:#0E7A5F;transition:width .3s ease}
#freshmsg{font-weight:bold}
#seeemail{margin:10px 0 4px}
@media (prefers-reduced-motion: reduce){#freshfill{transition:none}}
.story-strip{padding:12px 16px}
.story-strip .big{margin:0}
dialog#rawbox{border:3px solid #20242E;border-radius:16px;padding:18px;width:min(940px,94vw);background:#FFFDF4;color:#20242E;font-size:21px;line-height:1.7}
dialog#rawbox::backdrop{background:rgba(32,36,46,.55)}
#rawbox iframe{width:100%;height:62vh;border:2px solid #20242E;border-radius:8px;background:#FFFFFF;margin-top:10px}
.cardtitle{font-size:24px;font-weight:bold}
.step{display:flex;gap:12px;align-items:flex-start;margin-top:12px}
.num{background:#DCEBFF;color:#123A7A;border-radius:10px;font-weight:bold;padding:2px 10px;font-size:20px}
.box{border-radius:16px;padding:14px;margin-top:14px;border:3px solid;box-shadow:0 4px 0 rgba(32,36,46,.12);overflow-wrap:anywhere}
.blue{background:#DCEBFF;border-color:#2456A6}.blue b{color:#123A7A}
.amber{background:#FFE3B3;border-color:#9A5B00}.amber b{color:#6B3E00}
.purple{background:#EADCF8;border-color:#5B2EA6}.purple b{color:#351261}
.plain{background:#FFFDF4;border-color:#20242E}
.lbl{font-size:24px;font-weight:bold}
table{width:100%;border-collapse:collapse;font-size:21px}td{padding:8px;vertical-align:top}
textarea,input{width:100%;font-size:20px;font-family:Arial,Verdana,sans-serif;padding:10px;box-sizing:border-box;
border:2px solid #20242E;border-radius:10px;background:#FFFDF4}
button{font-size:22px;font-weight:bold;padding:12px 22px;margin-top:12px;background:#123A7A;color:#FFF6D6;
border:3px solid #123A7A;border-radius:12px;cursor:pointer;box-shadow:0 4px 0 rgba(32,36,46,.25)}
.langrow label{display:inline-block;border:3px solid #20242E;border-radius:999px;padding:4px 14px;
font-weight:bold;background:#FFFDF4;cursor:pointer;margin-right:8px;font-size:20px}
.langrow label:has(input:checked){background:#123A7A;color:#FFF6D6}
.langrow input{width:auto}
.langhelp{margin-top:10px;font-size:20px}
.langhelp summary{font-weight:bold;cursor:pointer;color:#123A7A}
.langhelp p{margin:8px 0 0}
.langswap{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:8px 0 4px}
.langswap.busy{opacity:.55}
.langbtn{font-size:20px;padding:6px 18px;margin-top:0;background:#FFFDF4;color:#123A7A}
.langbtn.on{background:#123A7A;color:#FFF6D6}
a{color:#123A7A;font-weight:bold}
a.btn{display:inline-block;box-sizing:border-box;background:#0E7A5F;color:#FFF6D6;border:3px solid #0E7A5F;border-radius:12px;
padding:12px 22px;font-size:22px;font-weight:bold;text-decoration:none;box-shadow:0 4px 0 rgba(32,36,46,.25);margin-top:10px}
.navrow{display:flex;gap:26px;flex-wrap:wrap;border-bottom:3px solid rgba(32,36,46,.15);padding:8px 0 12px;margin-bottom:6px}
.navrow a{text-decoration:none;color:#20242E}
.thinking{display:none;background:#123A7A;color:#FFF6D6;border-radius:16px;padding:18px 22px;font-size:24px;font-weight:bold;margin-bottom:14px}
.thinking .dot{display:inline-block;animation:blink 1s steps(1) infinite}
@keyframes blink{50%{opacity:.15}}
@media (prefers-reduced-motion: reduce){.thinking .dot{animation:none}}
.layout{display:block}
.cols2{display:block}
.trust div{margin-top:8px}
.why div{margin-top:10px}
@media(min-width:920px){.wrap{max-width:1080px}.layout{display:grid;grid-template-columns:minmax(0,1fr) 330px;gap:16px;align-items:start}.cols2{display:grid;grid-template-columns:1fr 1fr;gap:16px;align-items:start}.layout.even{grid-template-columns:1fr 1fr}}
"""

def _shell(inner, s):
    return f"""<!doctype html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>ClearDay</title><style>{CSS}</style></head><body><div class='wrap'><div class='thinking' id='thinking'><span class='dot'>&#9679;</span> <span data-i18n='thinking'>{s['thinking']}</span></div>{inner}</div><script>
function showThinking(){{var t=document.getElementById('thinking');if(t){{t.style.display='block';window.scrollTo(0,0);}}}}
document.addEventListener('submit',function(e){{if((e.target.getAttribute('action')||'').indexOf('/inbox/seed')>=0)return;showThinking();var b=e.target.querySelector('button[type=submit]');if(b){{b.disabled=true;}}}});
document.addEventListener('click',function(e){{var a=e.target.closest?e.target.closest('a.btn'):null;if(a){{var h=a.getAttribute('href')||'';if(h.indexOf('/inbox/clear')>=0||h.indexOf('sample=1')>=0||h.indexOf('/sample')>=0){{showThinking();}}}}var b=e.target.closest?e.target.closest('button[type=submit]'):null;if(b&&b.form&&(b.form.getAttribute('action')||'').indexOf('/inbox/seed')<0){{showThinking();}}}});

var STEP1=window.__fresh1, STEP2=window.__fresh2, creep=null;
function fresh(){{var msg=document.getElementById('freshmsg'),fill=document.getElementById('freshfill'),f=document.querySelector('#rawbox iframe');if(!msg||!fill){{land();return;}}var t0=Date.now();msg.textContent=STEP1;msg.style.display='';var se0=document.getElementById('seeemail');if(se0){{se0.style.display='none';}}fill.style.width='12%';var pct=12;if(creep){{clearInterval(creep);}}creep=setInterval(function(){{if(pct<72){{pct+=4;fill.style.width=pct+'%';}}}},120);fetch('/inbox/fresh',{{method:'POST'}}).then(function(r){{return r.json();}}).then(function(j){{var wait=Math.max(0,1600-(Date.now()-t0));setTimeout(function(){{if(creep){{clearInterval(creep);}}fill.style.width='88%';var done=function(){{if(f&&f.src.indexOf('/view/')<0){{return;}}fill.style.width='100%';msg.style.display='none';var se=document.getElementById('seeemail');if(se){{se.style.display='inline-block';}}if(f){{f.removeEventListener('load',done);}}}};if(j&&j.id&&f){{f.addEventListener('load',done);f.src='/mailpit/view/'+j.id;setTimeout(done,3000);}}else{{done();}}}},wait);}}).catch(function(){{if(creep){{clearInterval(creep);}}land();fill.style.width='100%';msg.style.display='none';var se2=document.getElementById('seeemail');if(se2){{se2.style.display='inline-block';}}}});}}
</script></body></html>"""

def _bar(right, s):
    # id='topbar' wraps the brand bar AND the nav row as one element, so
    # a language swap can replace the whole header (pill included) with
    # the fetched page's header in a single outerHTML swap.
    return f"""<div id='topbar'><div class='topbar'><div class='brand'><div class='mark'>C<span>&#9650;</span></div>
<div><h1>ClearDay</h1><div class='brandsub' data-i18n='brand_sub'>{s['brand_sub']}</div></div></div><div>{right}</div></div>
<div class='navrow'><a href='/' data-i18n='nav_clear'>{s['nav_clear']}</a><a href='/why' data-i18n='nav_why'>{s['nav_why']}</a><a href='/connected' data-i18n='nav_proof'>{s['nav_proof']}</a></div></div>"""

def _why_card(s):
    items = "".join(f"<div>&#10003; {s[k]}</div>" for k in ("why1", "why2", "why3", "why4", "why5"))
    return f"<div class='card why'><div class='cardtitle'>&#9670; {s['why_title']}</div>{items}</div>"

def render_why(lang="en"):
    s = S(lang)
    return _shell(f"""{_bar(f"<span class='pill'>&#9679; {s['brand_pill']}</span>", s)}
{_lang_buttons(lang)}
<div id='pagewrap'>
{_why_card(s)}
<div class='box plain'><p><a class='btn' href='/'>&#9993; {s['nav_clear']}</a></p></div>
</div>
<script>{_LANG_FETCH_JS}
var CD_FAIL={_FAIL_JSON};
var CD_WHY={{url:function(l){{return '/why?lang='+l;}},wrapId:'pagewrap'}};
cdWire(CD_WHY);
</script>""", s)

def render_followups_page(rows_html, lang="en"):
    s = S(lang)
    return _shell(f"""{_bar("", s)}
{_lang_buttons(lang)}
<div id='pagewrap'>
<div class='box blue'><span class='lbl'>&#9679; {s['followups_title']}</span>
<p class='big'><b>{s['demo_entries']}</b></p>
{rows_html}</div>
<p class='big'><a href='/'>{s['nav_clear']}</a></p>
</div>
<script>{_LANG_FETCH_JS}
var CD_FAIL={_FAIL_JSON};
var CD_FOLLOWUPS={{url:function(l){{return '/followups?lang='+l;}},wrapId:'pagewrap'}};
cdWire(CD_FOLLOWUPS);
</script>""", s)


def render_bulk(lang="en", waiting=0, results=None, counts=None, up=True):
    s = S(lang)
    bar = _bar("", s)
    if not up:
        return _shell(f"""{bar}
<div class='box plain'><span class='lbl'>&#9670; {s['bulk_title']}</span><div class='big'>{s['bulk_down']}</div></div>
<p class='big'><a href='/'>{s['nav_clear']}</a></p>""", s)
    if results is None:
        if waiting == 0:
            body = f"<div class='big'>{s['bulk_empty']}</div>"
        else:
            body = f"""<div class='big'><b>{waiting}</b> {s['bulk_waiting_one'] if waiting == 1 else s['bulk_waiting']}</div>
<form method='post' action='/bulk/clear'>
<input type='hidden' name='lang' value='{esc(lang)}'>
<p><button type='submit' class='bigbtn'>&#9993; {s['bulk_btn']}</button></p></form>
<p style='font-size:18px;'>{s['bulk_cap']}</p>"""
        return _shell(f"""{bar}
{_lang_buttons(lang)}
<div id='pagewrap'>
<div class='box blue'><span class='lbl'>&#9632; {s['bulk_title']}</span><div class='big'>{s['bulk_intro']}</div></div>
{body}
<p class='big'><a href='/'>{s['nav_clear']}</a></p>
</div>
<script>{_LANG_FETCH_JS}
var CD_FAIL={_FAIL_JSON};
var CD_BULK={{url:function(l){{return '/bulk?lang='+l;}},wrapId:'pagewrap'}};
cdWire(CD_BULK);
</script>""", s)
    counts = counts or {}
    all_actions = ""
    for r in results:
        for a in r.get("actions", []):
            all_actions += f"<div class='big'>&#9654; {esc(a)} <span style='font-size:18px;'>— {s['bulk_from']} {esc(r.get('sender',''))}</span></div>"
    if not all_actions:
        all_actions = f"<div class='big'>{s['no_actions'] if 'no_actions' in s else ''}</div>"
    # Slim results (dyslexic-reader lens, rounds 2-5, built Nov 28): the
    # combined must-do list above, then ONE short line per email - sender,
    # subject, first date - with the full clear page behind a tap.
    import re as _re
    _MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December|enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|diciembre"
    def _dateish(v):
        return bool(_re.search(r"\d{4}-\d{2}-\d{2}|\d{1,2}/\d{1,2}/\d{2,4}|" + _MONTHS, v or ""))
    lines = ""
    for r in results:
        first = ""
        lab = r.get("dates_labeled") or []
        dated = [(it.get("label", ""), it.get("value", "")) for it in lab if _dateish(it.get("value", ""))]
        if dated:
            # The line carries the date WITH its label, and a moved
            # meeting shows its NEW date - never the superseded one a
            # fast reader could anchor on (reader lens, Nov 28).
            new_lab = localized_date_label("New Meeting Date", lang)
            pick = next((v for l, v in dated if l == new_lab), None)
            if pick is not None:
                first = new_lab + ": " + pick
            else:
                first = next((f"{l}: {v}" for l, v in dated if l), dated[0][1])
        elif lab:
            first = lab[0].get("value", "")
        elif r.get("dates_numbers"):
            first = r["dates_numbers"][0]
        date_bit = f" — {esc(first)}" if first else ""
        lines += f"""<div class='bulkline' style='padding:8px 0;border-top:1px solid #d8cf9f'><span class='big'>&#9632; {esc(r.get('sender',''))} — {esc(r.get('subject',''))}{date_bit}</span> &middot; <a href='/inbox/clear?id={esc(r.get('mid',''))}&lang={esc(lang)}'>{s['bulk_open']}</a></div>"""
    cards = f"<div class='box plain'>{lines}</div>" if lines else ""
    skips = ""
    if counts.get("own"):
        skips += f"<div style='font-size:18px;'>{counts['own']} {s['bulk_skip_own']}</div>"
    if counts.get("dupe"):
        skips += f"<div style='font-size:18px;'>{counts['dupe']} {s['bulk_skip_dupe']}</div>"
    if counts.get("failed"):
        skips += f"<div style='font-size:18px;'>{counts['failed']} {s['bulk_failed']}</div>"
    more = ""
    if counts.get("remaining"):
        more = f"""<form method='post' action='/bulk/clear'>
<input type='hidden' name='lang' value='{esc(lang)}'>
<p><button type='submit' class='bigbtn'>&#9993; {s['bulk_btn']}</button></p></form>"""
    return _shell(f"""{bar}
<p class='big'><b>{len(results)}</b> {s['bulk_cleared_one'] if len(results) == 1 else s['bulk_cleared']}</p>
<div class='box amber'><span class='lbl'>&#9654; {s['bulk_all']}</span>{all_actions}</div>
{skips}
{cards}
{more}
<p class='big'><a href='/'>{s['another']}</a></p>""", s)

# ---------------------------------------------------------------------------
# Shared language-switch JS, split by need (loop 3). CORE carries the
# cookie write, the button mark, the current-language read, and the
# press guard - every page with language buttons ships it, and the
# home form ships ONLY this (its swap is an in-page dict swap, no
# fetch). The FETCH layer adds cdFetchSwap + cdWire and ships only on
# pages that swap by fetching: the clear page, the reply draft, the
# inbox, and the quiet pages (why / proof / bulk form / follow-ups),
# which melt in place through the same helper.
_LANG_CORE_JS = (
    "function cdSetLang(l){document.cookie='cdlang='+l+'; path=/; max-age=31536000';}"
    "function cdMark(l){document.querySelectorAll('[data-setlang]').forEach(function(b){"
    "var on=b.getAttribute('data-setlang')===l;b.classList.toggle('on',on);"
    "b.setAttribute('aria-pressed',on?'true':'false');});}"
    # Swap guards, shared by cdFetchSwap (the one fetch swapper):
    # a press on the already-active language is a no-op (it must not
    # burn a model call); while a swap is in flight further presses
    # are ignored; and every accepted press takes a sequence number,
    # so a response that arrives late can never overwrite the page a
    # newer press asked for.
    "function cdCur(){var b=document.querySelector('[data-setlang].on');"
    "return b?b.getAttribute('data-setlang'):'';}"
    "function cdGuard(l){if(l===cdCur()||window.__cdBusy){return 0;}"
    "window.__cdBusy=1;window.__cdSeq=(window.__cdSeq||0)+1;return window.__cdSeq;}"
)

_LANG_FETCH_JS = _LANG_CORE_JS + (
    "function cdFresh(seq){return seq===window.__cdSeq;}"
    "function cdDone(seq){if(seq===window.__cdSeq){window.__cdBusy=0;}}"
    # Snapshot cache (loop 3): the regions of each language this page
    # has already rendered, keyed by language - {wrap, topbar, extra}.
    # Seeded with the starting language at the first press and filled
    # from every fetched page, so switching BACK to a language is
    # instant: no second fetch, no second model call, no re-draft.
    "function cdSnap(root,opts){var o={wrap:null,topbar:null,extra:{}};"
    "var w=root.getElementById(opts.wrapId);if(w){o.wrap=w.innerHTML;}"
    "var tb=root.getElementById('topbar');if(tb){o.topbar=tb.outerHTML;}"
    "(opts.extra||[]).forEach(function(id){var el=root.getElementById(id);"
    "if(el){o.extra[id]=el.innerHTML;}});return o;}"
    "function cdApplySnap(snap,opts){if(!snap||snap.wrap==null){return 0;}"
    "var cur=document.getElementById(opts.wrapId);if(!cur){return 0;}"
    "cur.innerHTML=snap.wrap;"
    "if(snap.topbar){var ltb=document.getElementById('topbar');"
    "if(ltb){ltb.outerHTML=snap.topbar;}}"
    "(opts.extra||[]).forEach(function(id){if(snap.extra[id]!=null){"
    "var el=document.getElementById(id);if(el){el.innerHTML=snap.extra[id];}}});"
    "return 1;}"
    # cdFetchSwap: the ONE fetch swapper. Per page only the config
    # differs: opts = {url (string or fn(l)), init (fn(l) -> a state
    # object {fetch: <fetch init>, ...page fields}, or null to abort),
    # wrapId, extra (more region ids, swapped when both pages have
    # them), before(l), recapture(state), after(state), always()}.
    # The helper owns the rest: the guard, the busy look on the button
    # row, hiding last press's failure note, the snapshot cache, a
    # 60 s timeout (the server caps model calls at 45 s; a fetch that
    # never settles must not wedge the switch), swapping the wrap
    # region AND the #topbar header AND any extra regions, and - only
    # after the new regions are really in - setting the cookie and
    # marking the button. init's state object is handed to
    # recapture(state) just before the fetched regions land (so a
    # page can re-read live values the reader changed mid-flight) and
    # then to after(state). Any failure (fetch error, timeout,
    # missing wrap, aborted init) shows the #swapfail line IN THE
    # PRESSED LANGUAGE (from the page's CD_FAIL dict) and leaves the
    # page exactly as it was; a response that lands after the timeout
    # or after a newer press applies nothing. The application itself
    # runs under try/finally (loop 4): done() - busy look off, swap
    # guard released - executes even if applying the fetched regions
    # throws, so a bad page can never wedge the switch. Fetched
    # regions land through cdApplySnap, the same applier the cache
    # path uses (loop 5). The synchronous segments outside the fetch
    # are wrapped too (loop 5): a throw in the cache-hit application
    # or in opts.before lands on fail() + done(); the press-start
    # cache seed is best-effort only (it fills the switch-back cache
    # and nothing else reads it mid-press), so its throw is swallowed
    # and the swap proceeds.
    "function cdFetchSwap(l,opts){"
    "var seq=cdGuard(l);if(!seq){return;}"
    "if(!window.__cdCache){window.__cdCache={};}"
    "var startLang=cdCur();"
    "if(startLang&&!window.__cdCache[startLang]){"
    "try{window.__cdCache[startLang]=cdSnap(document,opts);}catch(e){}}"
    "var row=document.querySelector('.langswap');"
    "var sf=document.getElementById('swapfail');"
    "if(sf){sf.style.display='none';}"
    "if(row){row.classList.add('busy');}"
    "var settled=0,timer=null,ctl=null;"
    "function fail(){if(sf){"
    "if(window.CD_FAIL&&CD_FAIL[l]){"
    "var bb=sf.getElementsByTagName('b')[0];"
    "if(bb){bb.textContent=CD_FAIL[l];}else{sf.textContent=CD_FAIL[l];}}"
    "sf.style.display='';}}"
    "function done(){if(timer){clearTimeout(timer);timer=null;}"
    "if(row){row.classList.remove('busy');}"
    "if(opts.always){opts.always();}cdDone(seq);}"
    "var state;"
    "if(opts.init){try{state=opts.init(l);}catch(e){state=null;}"
    "if(state===null){fail();done();return;}}"
    # Cache hit: a confirmed swap with no fetch. init/after still
    # run, so the draft page's textarea transplant works identically.
    # A plain miss (cdApplySnap returns 0, no throw) falls through to
    # the fetch below; a throw anywhere in the application lands on
    # fail() + done() instead of wedging the switch (loop 5).
    "var hitDone=0,hitThrew=0;"
    "try{if(cdApplySnap(window.__cdCache[l],opts)){"
    "if(opts.after){opts.after(state);}"
    "cdSetLang(l);cdMark(l);hitDone=1;}}catch(e){hitThrew=1;}"
    "if(hitDone){done();return;}"
    "if(hitThrew){fail();done();return;}"
    # opts.before runs before the fetch starts; a throw there means
    # the swap never began - fail honestly, release the guard (loop 5).
    "if(opts.before){try{opts.before(l);}catch(e){fail();done();return;}}"
    "var fi=(state&&state.fetch)?state.fetch:{};"
    "if('AbortController' in window){try{ctl=new AbortController();"
    "fi.signal=ctl.signal;}catch(e){ctl=null;}}"
    "timer=setTimeout(function(){if(settled){return;}settled=1;"
    "if(ctl){try{ctl.abort();}catch(e){}}"
    "if(cdFresh(seq)){fail();}done();},60000);"
    "var url=(typeof opts.url==='function')?opts.url(l):opts.url;"
    "fetch(url,fi).then(function(r){return r.text();})"
    ".then(function(h){"
    "if(settled){return;}settled=1;"
    "try{"
    "if(cdFresh(seq)){"
    "var doc=new DOMParser().parseFromString(h,'text/html');"
    "if(opts.recapture){opts.recapture(state);}"
    "window.__cdCache[l]=cdSnap(doc,opts);"
    "if(cdApplySnap(window.__cdCache[l],opts)){"
    "if(opts.after){opts.after(state);}"
    "cdSetLang(l);cdMark(l);}"
    "else{fail();}}"
    "}finally{done();}})"
    ".catch(function(){if(settled){return;}settled=1;"
    "if(cdFresh(seq)){fail();}done();});}"
    # cdWire: the one click wiring for every fetch page (loop 3) -
    # it replaces the per-page querySelectorAll stubs.
    "function cdWire(opts){"
    "document.querySelectorAll('[data-setlang]').forEach(function(b){"
    "b.addEventListener('click',function(){"
    "cdFetchSwap(b.getAttribute('data-setlang'),opts);});});}"
)

# The switch-failure line in all three languages, embedded on fetch
# pages only, so a failed switch is reported in the language the
# reader PRESSED (loop 3), not the one they were leaving. The escape
# keeps a string from ever closing the <script> early, like the other
# dumps in this file.
_FAIL_JSON = json.dumps({c: STRINGS[c]["swap_failed"] for c in STRINGS},
                        ensure_ascii=False).replace("</", "<\\/")



def _lang_buttons(lang):
    """The EN / ES / VI switch row, led by the localized word for
    'Language' (the same STRINGS key the home form uses). The current
    language is marked (.on + aria-pressed); each fetch page's cdWire
    call listens for clicks on [data-setlang]. The hidden #swapfail
    line rides under the row: cdFetchSwap unhides it when a switch
    fails, first rewriting its text into the pressed language, and
    hides it again on the next press. (Loop 4: the old fail=False
    opt-out had no caller left - every page with this row fetches -
    so the flag is gone.)"""
    s = S(lang)
    btns = "".join(
        f"<button type='button' class='langbtn{' on' if c == lang else ''}' data-setlang='{c}' aria-pressed='{'true' if c == lang else 'false'}'>{c.upper()}</button>"
        for c in ("en", "es", "vi"))
    out = f"<div class='langswap' role='group' aria-label='Language'><b>{s['language']}</b>{btns}</div>"
    out += f"<div id='swapfail' class='big' style='display:none'><b>{s['swap_failed']}</b></div>"
    return out

def render_inbox(messages, lang="en", down=False):
    s = S(lang)
    if down:
        body = f"<div class='card'><p class='big'>{s['inbox_down']}</p></div>"
    elif not messages:
        body = f"<div class='card'><p class='big'>{s['inbox_empty']}</p></div>"
    else:
        cards = ""
        for m in messages:
            frm = m.get("From") or {}
            who = esc(frm.get("Name") or frm.get("Address") or "")
            when = esc((m.get("Created") or "")[:16].replace("T", " "))
            cards += (f"<div class='card'><div class='big'><b>{who}</b></div>"
                      f"<div class='big'>{esc(m.get('Subject') or '')}</div>"
                      f"<div>{when}</div>"
                      f"<p><a class='btn' href='/inbox/clear?id={esc(m.get('ID') or '')}&lang={lang}'>{s['inbox_clear']}</a></p></div>")
        body = cards
    return _shell(f"""{_bar(f"<span class='pill'>&#9679; {s['brand_pill']}</span>", s)}
{_lang_buttons(lang)}
<div id='inboxwrap'>
<h1>{s['inbox_title']}</h1>
<div class='card'><p>{s['inbox_line']}</p></div>
{body}
<div class='card'><form method='post' action='/inbox/seed?lang={lang}'><button type='submit'>{s['inbox_seed']}</button></form></div>
</div>
{_raw_card(s)}
<script>{_LANG_FETCH_JS}
var CD_FAIL={_FAIL_JSON};
var CD_INBOX={{url:function(l){{return '/inbox?lang='+l;}},wrapId:'inboxwrap',extra:['storycard'],
after:function(state){{var fs=document.getElementById('freshsteps');if(fs){{var s1=fs.getAttribute('data-s1'),s2=fs.getAttribute('data-s2');if(s1!=null){{window.__fresh1=s1;window.STEP1=s1;}}if(s2!=null){{window.__fresh2=s2;window.STEP2=s2;}}}}}}}};
cdWire(CD_INBOX);
</script>""", s)

def _story_note_html(s):
    parts = s['inbox_raw_note'].split("[[MAILPIT]]")
    note = esc(parts[0]) + (esc(parts[1]) if len(parts) > 1 else "")
    return note.replace(" .", ".").replace("\n", "<br><br>")

def _raw_card(s):
    btn = f"<a class='btn rawbtn' href='/mailpit/' target='_blank' rel='noopener' data-i18n='story_btn'>{s['story_btn']}</a>"
    lead = esc(s['inbox_raw_note'].split("[[MAILPIT]]")[0].split("\n")[0].strip())
    # Loop 4: the dialog's fresh() step lines ride in a hidden
    # #freshsteps element inside the storycard. A region swap replaces
    # innerHTML, so this card's <script> never re-runs on a swap - the
    # inbox page's CD_INBOX after hook reads these attributes off the
    # swapped-in card and reassigns the globals fresh() reads. (The
    # home form needs none of this: its dict swap handles the steps.)
    return f"""<div id='storycard'><div id='freshsteps' style='display:none' data-s1='{esc(s['fresh_step1'])}' data-s2='{esc(s['fresh_step2'])}'></div><div class='card story-strip'>
<div class='big' data-i18n='story_lead'>{lead}</div>
<div class='big' style='margin-top:8px;'>{btn}</div></div>
<dialog id='rawbox' aria-label="{esc(s['story_btn'])}">
<div id='storynote'>{_story_note_html(s)}</div>
<div class='cardtitle' style='margin-top:18px;' data-i18n='raw_dialog_title'>{s['raw_dialog_title']}</div>
<div id='freshmsg' data-i18n='fresh_step1'>{s['fresh_step1']}</div><div class='freshtrack'><div id='freshfill'></div></div>
<div><a class='btn' id='seeemail' href='#rawmail' style='display:none'><span data-i18n='see_email'>{s['see_email']}</span> &#8595;</a> <button type='button' class='btn' id='rawclose' data-i18n='raw_close_plain'>{s['raw_close_plain']}</button></div>
<iframe id='rawmail' src='/mailpit/' title='Mailpit' loading='lazy'></iframe>
</dialog>
<script>
window.__fresh1={json.dumps(s['fresh_step1']).replace("</", "<\\/")};window.__fresh2={json.dumps(s['fresh_step2']).replace("</", "<\\/")};
document.addEventListener('click',function(e){{var a=e.target.closest?e.target.closest('a.rawbtn'):null;if(a){{e.preventDefault();var d=document.getElementById('rawbox');if(d&&d.showModal){{d.showModal();fresh();}}else{{window.open(a.href,'_blank');}}}}
function land(){{fetch('/mailpit/api/v1/messages').then(function(r){{return r.json();}}).then(function(j){{var ms=j.messages||[];var m=null;for(var i=0;i<ms.length;i++){{if(ms[i].Subject==='Board meeting moved'){{m=ms[i];break;}}}}if(!m&&ms.length){{m=ms[0];}}if(m){{var f=document.querySelector('#rawbox iframe');if(f){{f.src='/mailpit/view/'+m.ID;}}}}}}).catch(function(){{}});}}var se3=e.target.closest?e.target.closest('#seeemail'):null;if(se3){{e.preventDefault();var f3=document.getElementById('rawmail');if(f3){{f3.scrollIntoView({{block:'nearest'}});}}}}var c=e.target.closest?e.target.closest('#rawclose'):null;if(c){{var d2=document.getElementById('rawbox');if(d2){{d2.close();}}}}}});
</script></div>"""

def render_form(extra="", lang="en", prefill=None):
    s = S(lang)
    checked = {code: ("checked" if code == lang else "") for code in STRINGS}
    pf = prefill or {}
    pf_sender = esc(pf.get("sender", ""))
    pf_subject = esc(pf.get("subject", ""))
    pf_text = esc(pf.get("text", ""))
    loaded = f"<p class='big' id='sampletop'><b>&#10003; <span data-i18n='sample_loaded'>{s['sample_loaded']}</span></b></p>" if pf else ""
    scroll = ("<script>window.addEventListener('load',function(){var el=document.getElementById('sampletop');"
              "if(el){setTimeout(function(){el.scrollIntoView({behavior:'smooth',block:'start'});},200);}});</script>") if pf else ""
    # Smooth language switch: the subset of STRINGS this page actually
    # displays, embedded as JS so a radio press can swap every tagged
    # text in place - no reload, typed field values untouched.
    swap_keys = ("brand_pill", "brand_sub", "nav_clear", "nav_why", "nav_proof", "thinking",
                 "hero1", "hero2", "hero_sub", "story_btn",
                 "raw_dialog_title", "fresh_step1", "fresh_step2", "see_email", "raw_close_plain",
                 "sample_title", "sample_line", "sample_btn", "sample_loaded",
                 "language", "lang_help_q", "lang_help",
                 "from", "subject", "paste", "demo_warn", "button",
                 "path_title", "path_sub", "step1", "step2", "step3",
                 "trust1", "trust2", "trust3")
    i18n = {}
    for _code, _d in STRINGS.items():
        _sub = {k: _d[k] for k in swap_keys if k in _d}
        _sub["story_lead"] = _d["inbox_raw_note"].split("[[MAILPIT]]")[0].split("\n")[0].strip()
        # The story dialog's note is HTML, not a tagged text: it rides
        # in the dict under its own key and the handler swaps the note
        # container's innerHTML (the dialog's other texts are tagged).
        _sub["story_note_html"] = _story_note_html(_d)
        i18n[_code] = _sub
    # '</' is escaped so a string can never close the <script> early.
    i18n_json = json.dumps(i18n, ensure_ascii=False).replace("</", "<\\/")
    return _shell(f"""{_bar(f"<span class='pill'>&#9679; <span data-i18n='brand_pill'>{s['brand_pill']}</span></span>", s)}
<div class='hero'><span data-i18n='hero1'>{s['hero1']}</span>, <span class='accent' data-i18n='hero2'>{s['hero2']}</span></div>
<div class='big' data-i18n='hero_sub'>{s['hero_sub']}</div>
<div class='layout'><div>
{_raw_card(s)}
{extra}
<div class='card'><div class='cardtitle'>&#9654; <span data-i18n='sample_title'>{s['sample_title']}</span></div>
<div data-i18n='sample_line'>{s['sample_line']}</div>
<p><a class='btn' href='/?sample=1&lang={lang}' data-i18n='sample_btn'>{s['sample_btn']}</a></p></div>
{loaded}
<div class='card'><form method='post'>
<p class='big'><b data-i18n='language'>{s['language']}</b></p>
<p class='langrow'>
<label><input type='radio' name='lang' value='en' {checked['en']}> EN</label>
<label><input type='radio' name='lang' value='es' {checked['es']}> ES</label>
<label><input type='radio' name='lang' value='vi' {checked['vi']}> VI</label></p>
<details class='langhelp'><summary data-i18n='lang_help_q'>{s['lang_help_q']}</summary><p data-i18n='lang_help'>{s['lang_help']}</p></details>
<p><label class='big'><b data-i18n='from'>{s['from']}</b></label><input name='sender' placeholder='Maria Lopez' value='{pf_sender}'></p>
<p><label class='big'><b data-i18n='subject'>{s['subject']}</b></label><input name='subject' placeholder='Meeting moved' value='{pf_subject}'></p>
<p><label class='big'><b data-i18n='paste'>{s['paste']}</b></label><textarea name='text' rows='10'>{pf_text}</textarea></p>
<p class='big'><b data-i18n='demo_warn'>{s['demo_warn']}</b></p>
<button type='submit' data-i18n='button'>{s['button']}</button></form></div>
</div><div>
<div class='card'><div class='cardtitle'>&#9632; <span data-i18n='path_title'>{s['path_title']}</span></div>
<div data-i18n='path_sub'>{s['path_sub']}</div>
<div class='step'><div class='num'>01</div><div><b data-i18n='step1'>{s['step1']}</b></div></div>
<div class='step'><div class='num'>02</div><div><b data-i18n='step2'>{s['step2']}</b></div></div>
<div class='step'><div class='num'>03</div><div><b data-i18n='step3'>{s['step3']}</b></div></div></div>
<div class='card trust'><div>&#10003; <span data-i18n='trust1'>{s['trust1']}</span></div><div>&#10003; <span data-i18n='trust2'>{s['trust2']}</span></div><div>&#10003; <span data-i18n='trust3'>{s['trust3']}</span></div></div>
</div></div>
<p class='big'><a href='/' data-i18n='nav_clear'>{s['nav_clear']}</a></p>{scroll}<script>{_LANG_CORE_JS}
var I18N={i18n_json};document.querySelectorAll('input[name=lang]').forEach(function(r){{r.addEventListener('change',function(){{cdSetLang(r.value);var d=I18N[r.value];if(!d){{return;}}document.querySelectorAll('[data-i18n]').forEach(function(el){{var k=el.getAttribute('data-i18n');if(d[k]!=null){{el.textContent=d[k];}}}});var sn=document.getElementById('storynote');if(sn&&d.story_note_html!=null){{sn.innerHTML=d.story_note_html;}}if(d.fresh_step1!=null){{window.__fresh1=d.fresh_step1;window.STEP1=d.fresh_step1;}}if(d.fresh_step2!=null){{window.__fresh2=d.fresh_step2;window.STEP2=d.fresh_step2;}}document.querySelectorAll("a[href*='sample=1']").forEach(function(a){{a.href='/?sample=1&lang='+r.value;}});document.documentElement.lang=r.value;}});}});</script>""", s)

def _dates_html(p, s):
    """The DATES + NUMBERS lines: labeled when the rules found cue words
    ('Reply by: Friday, November 27'), plain when they did not."""
    lab = p.get("dates_labeled") or []
    if lab:
        return "".join(
            f"<div style='font-size:26px'><b>{esc((it.get('label') + ': ') if it.get('label') else '')}{esc(it.get('value', ''))}</b></div>"
            for it in lab)
    return "".join(f"<div style='font-size:26px'><b>{esc(d)}</b></div>" for d in p.get("dates_numbers", [])) or f"<div class='big'>{s['no_dates']}</div>"

def render_page(p):
    s = S(p.get("lang", "en"))
    actions = "".join(f"<div class='big'>{i}. {esc(a)}</div>" for i, a in enumerate(p.get("actions", []), 1))
    facts = "".join(f"<tr><td style='width:32%'><b>{esc(k)}</b></td><td>{esc(v)}</td></tr>" for k, v in (p.get("facts") or {}).items())
    dates = _dates_html(p, s)
    steps = " &rarr; ".join(esc(x) for x in p.get("steps", []))
    risk_text = esc(p["risk"]) if p.get("risk") else s["risk_none"]
    risk = f"<div class='box plain'><span class='lbl'>&#9650; {s['risk']}</span><div class='big'>{risk_text}</div></div>"
    if p.get("source") == "model":
        short_model = esc(str(p.get("model_name", "")).split("/")[-1])
        pill = f"<span class='pill pill-ai' id='srcpill'>&#9679; {s['ai_live']}" + (f" &middot; {short_model}" if short_model else "") + "</span>"
    else:
        pill = f"<span class='pill' id='srcpill'>&#9670; {s['ai_rules']}</span>"
    reply_card = ""
    if p.get("_text") is not None:
        can_send = bool(p.get("_addr"))
        btn = s['reply_btn'] if can_send else s['reply_btn_draft']
        reply_card = f"""<div class='card replycard'><div class='cardtitle'>&#9993; {s['reply_title']}</div>
<div class='big'><b>{s['reply_next']}</b></div>
<form method='post' action='/reply'>
<input type='hidden' name='mid' value='{esc(p.get("_mid", ""))}'>
<input type='hidden' name='sender' value='{esc(p.get("sender", ""))}'>
<input type='hidden' name='subject' value='{esc(p.get("_subject", ""))}'>
<input type='hidden' name='lang' value='{esc(p.get("lang", "en"))}'>
<textarea name='text' style='display:none'>{esc(p.get("_text", ""))}</textarea>
<p><button type='submit' class='bigbtn'>&#9993; {btn}</button></p></form>
</div>"""
    # '</' is escaped so a string can never close the <script> early.
    think_json = json.dumps({c: STRINGS[c]['thinking'] for c in STRINGS}, ensure_ascii=False).replace("</", "<\\/")
    return _shell(f"""{_bar(pill, s)}
{_lang_buttons(p.get('lang', 'en'))}
<div id='clearwrap'>
<p class='big'><b>{s['demo_page']}</b></p>
<p style='font-size:18px;overflow-wrap:anywhere'>{s['source']}: {esc(p.get('sender',''))} &middot; {esc(p.get('source_date',''))}</p>
<div class='layout even'><div>
<div class='box blue'><span class='lbl'>&#9632; {s['what']}</span><div class='big'>{esc(p.get('what',''))}</div></div>
<div class='box amber'><span class='lbl'>&#9654; {s['do']}</span>{actions}</div>
<div class='box purple'><span class='lbl'>&#9679; {s['facts']}</span><table>{facts}</table></div>
</div><div>
<div class='box plain'><span class='lbl'>&#9670; {s['dates']}</span>{dates}</div>
{reply_card}
{risk}
</div></div>
<p class='big'><a href='/'>{s['another']}</a></p></div>
<script>{_LANG_FETCH_JS}
var CD_FAIL={_FAIL_JSON};
var THINK={think_json};
var CD_CLEAR={{url:'/',wrapId:'clearwrap',
init:function(l){{var form=document.querySelector('#clearwrap form[action="/reply"]');if(!form){{return null;}}var fd=new FormData(form);var body=new URLSearchParams();body.set('sender',fd.get('sender')||'');body.set('subject',fd.get('subject')||'');body.set('text',fd.get('text')||'');body.set('lang',l);var midv=fd.get('mid')||'';if(midv){{body.set('mid',midv);}}return {{fetch:{{method:'POST',headers:{{'Content-Type':'application/x-www-form-urlencoded'}},body:body.toString()}}}};}},
before:function(l){{var ts=document.querySelector('#thinking [data-i18n="thinking"]');if(ts&&THINK[l]){{ts.textContent=THINK[l];}}var tb=document.getElementById('thinking');if(tb){{tb.style.display='block';}}}},
always:function(){{var tb=document.getElementById('thinking');if(tb){{tb.style.display='none';}}}}}};
cdWire(CD_CLEAR);
</script>""", s)

def render_reply_draft(to, subject, body_text, lang="en", mid="", addr="", source="rules", model_name="", found=False, orig="", mode="", orig_body="", token=""):
    s = S(lang)
    if source == "model":
        short_model = esc(str(model_name or "").split("/")[-1])
        pill = f"<span class='pill pill-ai'>&#9679; {s['ai_live']}" + (f" &middot; {short_model}" if short_model else "") + "</span>"
    else:
        pill = f"<span class='pill'>&#9670; {s['ai_rules']}</span>"
    box = "width:100%;font-size:21px;line-height:1.7;font-family:Arial,Verdana,sans-serif;padding:12px;margin-top:12px;box-sizing:border-box;"
    title = s['trans_title'] if mode == "translated" else s['reply_draft_title']
    send_form = ""
    if addr:
        found_box = f"<div class='box plain' style='border-color:#0E7A5F;background:#EFFAF4'><div class='big'><b>&#10003; {s['found_addr']} {esc(addr)}</b></div></div>" if found else ""
        lname = s['lang_' + orig] if orig in ("en", "es", "vi") else ""
        orig_box, extra_btns = "", ""
        if mode == "translated":
            orig_box = f"<div class='box plain'><div class='big'><b>{s['trans_note'].format(name=esc(lname))}</b></div></div>"
        elif mode == "failed":
            orig_box = f"<div class='box amber'><div class='big'><b>{s['trans_failed']} {s['trans_retry']}</b></div></div>"
            extra_btns = f"<p style='margin-top:12px'><button type='submit' name='notranslate' value='1' class='bigbtn'>{s['send_mine']}</button></p>"
        elif orig and orig != lang:
            orig_box = f"<div class='box plain'><div class='big'><b>{s['came_in'].format(name=esc(lname))} {s['goes_back'].format(name=esc(lname))}</b></div></div>"
            extra_btns = f"<p style='margin-top:12px'><button type='submit' formaction='/reply/translate' class='bigbtn'>{s['see_version'].format(name=esc(lname))}</button></p>"
        send_form = found_box + orig_box + f"""<form method='post' action='/reply/send'>
<input type='hidden' name='mid' value='{esc(mid)}'>
<input type='hidden' name='to' value='{esc(addr)}'>
<input type='hidden' name='subject' value='{esc(subject)}'>
<input type='hidden' name='lang' value='{esc(lang)}'>
{"<input type='hidden' name='orig' value='" + esc(orig) + "'>" if orig else ""}
{"<input type='hidden' name='translated' value='1'>" if mode == "translated" else ""}
{"<input type='hidden' name='wrote' value='" + esc(orig_body) + "'>" if mode == "translated" and orig_body else ""}
<p style='margin-top:12px'><button type='submit' class='bigbtn sendbtn'>{s['send_btn']}</button></p>
{extra_btns}
<p class='big'><a href='/'>{s['dont_send']}</a></p>
<div>{s['edit_hint']}</div>
<textarea name='body' rows='9' style='{box}'>{esc(body_text)}</textarea></form>"""
    else:
        send_form = f"""<div class='box amber'><span class='lbl'>&#9650; {s['no_send_here']}</span><div class='big'>{s['no_send_why']}</div></div>
<div>{s['edit_hint']}</div>
<textarea rows='9' style='{box}'>{esc(body_text)}</textarea>
<p class='big'>{s['reply_draft_only']}</p>"""
    # Frame-swap state: everything this page renders from, carried as
    # hidden inputs so the swap script can hand it to /reply/frame and
    # get the same page back in another language. Frame only - the
    # reader's edited body is restored byte for byte by the script.
    frame_state = f"""<div id='cdframe' style='display:none'>
<input type='hidden' name='f_to' value='{esc(to)}'>
<input type='hidden' name='f_addr' value='{esc(addr)}'>
<input type='hidden' name='f_subject' value='{esc(subject)}'>
<input type='hidden' name='f_mid' value='{esc(mid)}'>
<input type='hidden' name='f_orig' value='{esc(orig)}'>
<input type='hidden' name='f_mode' value='{esc(mode)}'>
<input type='hidden' name='f_orig_body' value='{esc(orig_body)}'>
<input type='hidden' name='f_found' value='{"1" if found else ""}'>
<input type='hidden' name='f_source' value='{esc(source)}'>
<input type='hidden' name='f_model' value='{esc(model_name)}'>
<input type='hidden' name='f_token' value='{esc(token)}'>
</div>"""
    return _shell(f"""{_bar(pill, s)}
{_lang_buttons(lang)}
<div id='draftwrap'>
{frame_state}
<h1>{title}</h1>
<p class='big'><b>{s['draft_check']}</b></p>
<div class='card'><div class='big'><b>{s['reply_to']}:</b> {esc(to)}</div>
<div class='big'><b>{s['reply_subject']}:</b> {esc(subject)}</div>
{send_form}</div>
<p class='big'><a href='/'>{s['another']}</a></p>
</div>
<script>{_LANG_FETCH_JS}
var CD_FAIL={_FAIL_JSON};
var CD_DRAFT={{url:'/reply/frame',wrapId:'draftwrap',
init:function(l){{var wrap=document.getElementById('draftwrap');if(!wrap){{return null;}}var ta=wrap.querySelector('textarea');var cur=ta?ta.value:'';function gv(n){{var el=wrap.querySelector('[name="'+n+'"]');return el?el.value:'';}}var body=new URLSearchParams();body.set('to',gv('f_to'));body.set('addr',gv('f_addr'));body.set('subject',gv('f_subject'));body.set('body',cur);body.set('lang',l);body.set('mid',gv('f_mid'));body.set('orig',gv('f_orig'));body.set('mode',gv('f_mode'));body.set('orig_body',gv('f_orig_body'));body.set('found',gv('f_found'));body.set('source',gv('f_source'));body.set('model_name',gv('f_model'));body.set('token',gv('f_token'));return {{fetch:{{method:'POST',headers:{{'Content-Type':'application/x-www-form-urlencoded'}},body:body.toString()}},body:cur}};}},
recapture:function(state){{var wrap=document.getElementById('draftwrap');var ta=wrap?wrap.querySelector('textarea'):null;if(ta&&state&&ta.value!==state.body){{state.body=ta.value;}}}},
after:function(state){{var wrap=document.getElementById('draftwrap');var nta=wrap?wrap.querySelector('textarea'):null;if(nta&&state){{nta.value=state.body;}}}}}};
cdWire(CD_DRAFT);
</script>""", s)

def render_reply_sent(to, subject, body_text, sent, lang="en", wrote="", sent_lang=""):
    s = S(lang)
    title = s['reply_sent_title'] if sent else s['reply_draft_title']
    if wrote and sent_lang in ("en", "es", "vi"):
        bodies = (f"<div class='box plain'><span class='lbl'>{s['you_wrote']}</span>"
                  f"<div style='white-space:pre-wrap;font-size:21px;line-height:1.7;margin-top:8px;'>{esc(wrote)}</div></div>"
                  f"<div class='box plain'><span class='lbl'>{s['sent_in'].format(name=esc(s['lang_' + sent_lang]))}</span>"
                  f"<div style='white-space:pre-wrap;font-size:21px;line-height:1.7;margin-top:8px;'>{esc(body_text)}</div></div>")
    else:
        bodies = f"<div style='white-space:pre-wrap;font-size:21px;line-height:1.7;margin-top:12px;'>{esc(body_text)}</div>"
    fail_line = "" if sent else f"<p class='big'><b>{s['sent_failed']}</b></p>\n"
    return _shell(f"""{_bar(f"<span class='pill'>&#9679; {s['brand_pill']}</span>", s)}
<h1>{title}</h1>
{fail_line}<div class='card'><div class='big'><b>{s['reply_to']}:</b> {esc(to)}</div>
<div class='big'><b>{s['reply_subject']}:</b> {esc(subject)}</div>
{bodies}</div>
{("<p class='big'><b>" + s['sent_see'] + "</b></p><p><a class='btn bigbtn' href='/mailpit/' target='_blank' rel='noopener'>" + s['sent_both'] + "</a></p>") if sent else ""}
<p class='big'><a href='/'>{s['back_clear']}</a></p>""", s)


def render_connected(proof, lang="en", checked=""):
    s = S(lang)
    gh = proof.get("github") or {}
    tg = proof.get("together") or {}

    def pill(ok):
        return (f"<span class='pill pill-ai'>&#9679; {s['proof_live']}</span>" if ok
                else f"<span class='pill'>&#9670; {s['proof_down']}</span>")

    def stat(n, label):
        return f"<div class='stat'><div class='n'>{esc(str(n))}</div><div class='l'>{label}</div></div>"

    if gh.get("ok"):
        gh_html = f"""<div class='card'><div class='cardtitle'>&#9632; GitHub {pill(True)}</div>
<div class='stats'>{stat(gh.get('repos', '-'), s['t_repos'])}{stat(gh.get('rate_left', '-'), s['t_rate'])}{stat(gh.get('commit_sha', '-'), s['t_commit'])}</div>
<div class='prow'><b>{s['r_account']}:</b> {esc(gh.get('login', ''))} &middot; clearday</div>
<div class='prow'><b>{esc(gh.get('commit_msg', ''))}</b> ({esc(gh.get('commit_date', ''))})</div>
<div class='prow'><b>{s['r_updated']}:</b> {esc(gh.get('repo_updated', ''))}</div>
<div class='prow'><b>{s['proof_source']}:</b> Sprites GitHub connector &middot; api.sprites.dev &middot; GET /user, /repos, /rate_limit &middot; {s['proof_ms']} {gh.get('ms', '-')} ms</div></div>"""
    else:
        gh_html = f"""<div class='card'><div class='cardtitle'>&#9632; GitHub {pill(False)}</div>
<div class='prow'>{esc(gh.get('error', ''))}</div></div>"""
    if tg.get("ok"):
        onlist = "&#10003; " + s['r_onlist'] if tg.get("on_list") else s['proof_down']
        tg_html = f"""<div class='card'><div class='cardtitle'>&#9654; Together AI {pill(True)}</div>
<div class='stats'>{stat(tg.get('models_count', '-'), s['t_models'])}{stat(tg.get('tokens_total', '-'), s['t_tokens'])}{stat(str(tg.get('call_ms', '-')) + ' ms', s['t_speed'])}</div>
<div class='prow'><b>{s['r_model']}:</b> {esc(tg.get('model', ''))} &middot; {onlist}</div>
<div class='prow'><b>{s['proof_ask']}:</b> &ldquo;Answer in one short sentence: what is 2 + 2?&rdquo;</div>
<div class='prow'><b>{s['proof_said']}:</b> &ldquo;{esc(tg.get('answer', ''))}&rdquo;</div>
<div class='prow'><b>{s['r_callid']}:</b> {esc(tg.get('call_id', ''))}</div>
<div class='prow'><b>{s['proof_source']}:</b> Sprites Custom API connector &middot; api.together.xyz &middot; GET /models + POST /chat/completions</div></div>"""
    else:
        tg_html = f"""<div class='card'><div class='cardtitle'>&#9654; Together AI {pill(False)}</div>
<div class='prow'>{esc(tg.get('error', ''))}</div></div>"""
    return _shell(f"""{_bar(f"<span class='pill'>&#9679; {s['brand_pill']}</span>", s)}
{_lang_buttons(lang)}
<div id='pagewrap'>
<div class='hero' style='font-size:34px'>&#9670; {s['proof_title']}</div>
<div class='big'>{s['proof_sub']}</div>
<div class='big'><b>{s['proof_checked']}:</b> {esc(checked)}</div>
<div class='cols2'>
{gh_html}
{tg_html}
</div>
<div class='big'>{s['proof_note']}</div>
<div class='box plain'><p><a class='btn' href='/'>&#9993; {s['nav_clear']}</a></p></div>
</div>
<script>{_LANG_FETCH_JS}
var CD_FAIL={_FAIL_JSON};
var CD_CONNECTED={{url:function(l){{return '/connected?lang='+l;}},wrapId:'pagewrap'}};
cdWire(CD_CONNECTED);
</script>""", s)
