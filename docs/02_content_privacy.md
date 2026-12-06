# Content, privacy and ethics — T2

Content baseline following requirements commit 3acf9a6. This document specifies publication policy and planned content; implementation and release checks are recorded separately in T6 and T8.

## Content inventory (kk, ru, en)

The following original content inventory covers Kazakh, Russian and English. The wording is based on the author’s supplied facts; final language acceptance is part of release testing.

| ID / section | English | Russian | Kazakh | Source / owner |
|---|---|---|---|---|
| C01 / intro | Information Systems student; interested in programming, databases and infrastructure. | Студентка информационных систем; интересуюсь программированием, базами данных и инфраструктурой. | Ақпараттық жүйелер мамандығының студентімін; бағдарламалау, деректер базасы және инфрақұрылым қызықтырады. | Student; AI-assisted wording |
| C02 / education | KBTU, Information Systems, third year, since 2024. Previous education: secondary school No. 277, Baikonur. | КБТУ, информационные системы, 3 курс, с 2024 года. Средняя школа №277, Байконур. | ҚБТУ, Ақпараттық жүйелер, 3-курс, 2024 жылдан бастап. №277 орта мектеп, Байқоңыр. | Student |
| C03 / subjects | Programming I and II; algorithms and data structures; databases; web development; object-oriented programming; computer architecture; networks; data storage and analysis; discrete mathematics; calculus; linear algebra. | Основы программирования I и II; алгоритмы и структуры данных; базы данных; веб-разработка; ООП; архитектура компьютеров; сети; хранение и анализ данных; дискретная математика; математический анализ; линейная алгебра. | Бағдарламалау негіздері I және II; алгоритмдер және деректер құрылымдары; деректер базасы; веб-әзірлеу; объектіге бағытталған бағдарламалау; компьютер архитектурасы; желілер; деректерді сақтау және талдау; дискретті математика; математикалық талдау; сызықтық алгебра. | Student course list; no grades retained |
| C04 / activities | Basketball and detective fiction. Informatics tutoring and educational mentoring at JUZ40 since 2025; three Employee of the Month recognitions; participation in mathematics and informatics olympiads. | Баскетбол и детективы. Куратор и преподаватель информатики в JUZ40 с 2025 года; трижды сотрудник месяца; участие в олимпиадах по математике и информатике. | Баскетбол және детектив кітаптар. 2025 жылдан бері JUZ40-та куратор және информатика оқытушысы; үш рет ай қызметкері атанған; математика және информатика олимпиадаларына қатысқан. | Author-provided biography |
| C05 / projects | Smart Campus; AutoShop; Snake; PostgreSQL PhoneBook; Web Development coursework. Team contributions labelled as such. | Smart Campus; AutoShop; «Змейка»; телефонный справочник PostgreSQL; учебные проекты по веб-разработке. Командный вклад обозначается отдельно. | Smart Campus; AutoShop; «Жылан» ойыны; PostgreSQL телефон анықтамалығы; веб-әзірлеу бойынша оқу жобалары. Командалық үлес бөлек көрсетіледі. | Author and respective project contributors; original descriptions only |
| C06 / plans | Develop frontend and AI development skills; pursue a master's degree. | Развиваться во frontend-разработке и ИИ; продолжить обучение в магистратуре. | Frontend әзірлеу және жасанды интеллект бағыттарында даму; магистратурада оқу. | Student aspirations |
| C07 / contact | Professional GitHub profile. | Профессиональный профиль GitHub. | Кәсіби GitHub профилі. | Student |
| C08 / privacy | No visitor accounts, analytics or server-side contact forms are planned. Language preference may be saved locally. Hosting provider may process technical access logs. | Не предусмотрены аккаунты посетителей, аналитика и серверные формы. Выбор языка может сохраняться локально. Хостинг может обрабатывать технические журналы доступа. | Келуші аккаунттары, аналитика және серверлік байланыс формалары жоспарланбаған. Тіл таңдауы жергілікті сақталуы мүмкін. Хостинг техникалық кіру журналдарын өңдеуі мүмкін. | Project design; verify against final implementation |
| C09 / photographs | Selected personal portraits from eight supplied photographs. | Избранные портреты из восьми личных фотографий. | Сегіз жеке фотосуреттің ішінен таңдалған портреттер. | Personal collection; photographer attribution not individually documented |
| C10 / interface | Navigation, buttons, accessibility labels, alt text and metadata to be translated in all three languages. | Навигация, кнопки, доступные подписи, альтернативный текст и метаданные на трёх языках. | Навигация, батырмалар, қолжетімділік белгілері, балама мәтін және метадеректер үш тілде. | Original project text, AI-assisted; implemented and checked in offline Chromium |

## Public / private / omitted

| Detail | Classification | Decision |
|---|---|---|
| Display name and general academic profile | Public | Use the supplied biography; verify final wording before launch. |
| School and employer name | Public (optional detail) | Limit to the education and professional context; no addresses or schedules. |
| Academic subjects and skills | Public | Use verified descriptions, no grades or unsupported proficiency claims. |
| Awards and activities | Public | Author-reported facts only; no invented prizes or certificates. |
| Career interests and postgraduate plans | Public | Clearly described as aspirations. |
| Personal photographs | Private originals; selected derivatives public | Use only privacy-reviewed, metadata-stripped portraits; no private originals in Git. |
| Student identifier, course group | Administrative only | Required submission metadata only; do not repeat on website. Public repository naming and submission metadata follow course rules; resolve privacy concerns with teacher. |
| Grades, GPA, transcript, home address, private email, phone, exact schedules | Omitted | Never publish or commit. |
| Learner names, phone numbers, results, internal employer records | Omitted | Do not expose third-party information or screenshots containing it. |
| Passwords, tokens, hosting credentials | Private | Never commit, even temporarily. |

## Permissions

Personal photographs from the student's own collection, originally taken for personal and professional use. Selected by the student for inclusion in the academic portfolio. No separate copyright license or transfer is asserted. Use selected portraits for the portfolio; retain originals privately, remove metadata and interface overlays, and exclude the gallery image containing third-party artwork unless separate rights are established. No copied reference-site graphics, text or layouts will be used. Team-project screenshots and code are not redistributed; descriptions are original and contributions are attributed. No separate photographer permission is claimed.

## Risk assessment: oversharing, copyright, false claims, bias, account security

| Risk | Likelihood / impact | Mitigation | Residual / status |
|---|---|---|---|
| Oversharing | Medium / High | Minimize identity details; review public profile and photos; omit learner information and private contact details. | Visible site reviewed; history and external profiles outside scan scope |
| Copyright | Medium / High | Record the student-reported provenance; omit third-party artwork; use system fonts and original CSS; do not redistribute team assets. | Selected WebP derivatives shipped; provenance recorded |
| False claims | Medium / High | Student checks every biography and project statement; distinguish team work and current learning from completed achievements. | Student supplied facts and reviewed site; external claims not independently certified |
| Bias and translation | Medium / Medium | Review kk/ru/en text for meaning, accuracy and respectful terminology; avoid stereotypes. | Student reported all three languages working; localized strings and metadata checked offline |
| Account security | Medium / High | Use unique passwords and MFA where available; review repository history and links for secrets; no credentials in evidence. | Common credential-pattern scan of shipped source completed; account settings and Git history outside scope |

## Contact method

Selected contact method: professional GitHub profile (https://github.com/Aidanagit666). Review its publicly visible personal contact details before linking. No direct personal email, telephone, visitor data collection or private messaging form is planned. No authentication is required.

## Publication gates

Verify project links and code for secrets, verify final asset permissions and metadata, review translations and factual claims, and obtain actual teacher feedback where available. This document records planning decisions, not completed tests or approvals.


## Link review — 5 December 2026

Public repository landing pages for Smart Campus, AutoShop and WEB-DEV were reachable during the AI-assisted review. AutoShop describes an Angular and Django REST shop with catalog, cart and orders. This is an availability check only, not a source-code or history security audit. The PhoneBook lab_10 path could not be retrieved by the review tool; the author later reported that all five project links work; external repository content was not audited. Snake is described from the author’s coursework account. The separate team Web Development repository is not identified; use a coursework description rather than an invented URL. Keep direct project links off the site until their public content and history have been checked for credentials and private data. No external project code is reused.

## Publication acceptance

Check the three language versions, navigation, alternative text, metadata and factual descriptions against this inventory. Record real results in T6. The portfolio contains no internal review notes, grades, student records or placeholder claims. This is a design constraint, not a claim that implementation has already passed inspection.

## Implementation update — 2026-12-06

V4 contains three selected local WebP portraits (`portrait.webp`, `about.webp`, `activities.webp`). They are treated as decorative illustrations in the HTML, with empty alt attributes and hidden decorative containers. The V4 archive contains no EXIF, XMP or ICC metadata in these images. The student selected these photographs for the portfolio; individual photographer attribution and any separate copyright license are not documented. Original photographs remain outside the repository.

The implemented content includes eleven completed-learning cards (Programming I and II are combined), five current learning areas, five academic projects, teaching experience, hobbies and career aspirations. The author reported that all three language controls and project links work; metadata and dictionary coverage were subsequently checked in offline Chromium; external repository content remains outside the scan scope. All six GitHub links were updated to open in a new tab using `target="_blank"` and `rel="noopener noreferrer"`.

The GitHub profile screenshot containing a personal email was excluded from the implementation evidence archive. Before publication, review the public profile and all evidence for private details; keep only approved materials. The link-review notes above are historical, not a complete security audit.
