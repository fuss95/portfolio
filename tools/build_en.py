import re
h=open('index.html').read()
T=[
('<html lang="ko">','<html lang="en">'),
('<title>김병준 · Portfolio</title>','<title>ByungJoon Kim · Portfolio</title>'),
('''content="현장 관계자들의 다양한 '언어'를 번역하는 김병준의 포트폴리오. 글로벌 행사 커뮤니케이션, 게임 프로젝트 매니지먼트, 연구 경험."''','''content="Games, and everyone it takes to make them. Game designer and project manager working across research, development, and international events."'''),
('content="김병준 · Portfolio"','content="ByungJoon Kim · Game Designer &amp; Project Manager"'),
('''content="현장 관계자들의 다양한 '언어'를 번역합니다."''','''content="Games, and everyone it takes to make them. Game designer and project manager working across research, development, and international events."'''),
('본문으로 건너뛰기','Skip to content'),
('<a class="nav__brand" href="#top">김병준</a>','<a class="nav__brand" href="#top">ByungJoon Kim</a>'),
('aria-label="메뉴 열기"','aria-label="Open menu"'),('aria-label="섹션"','aria-label="Sections"'),
("<h1>현장 관계자들의 다양한<br><em>'언어'</em>를 번역하는<br>김병준입니다.</h1>",'<h1><em>Games,</em> and everyone<br>it takes to make them.</h1>\n        <p class="hero__sub">ByungJoon Kim · Game designer and project manager working across research, development, and international events.</p>'),
('alt="김병준 프로필 사진"','alt="Portrait of ByungJoon Kim"'),
('성균관대학교 게임디자인학과(석사) 수료',"Sungkyunkwan University<small>Master's coursework completed, Game Design</small>"),
('성균관대학교 영상학과(학사) 졸업',"Sungkyunkwan University<small>Bachelor's degree, Film, Television &amp; Multimedia</small>"),
('중국천진메이쟝중고등학교 졸업','Meijiang Middle &amp; High School<small>Tianjin, China</small>'),
('KBS 보도국 국회출입기자단 (오디오맨)','KBS News Division<small>Audio Assistant, National Assembly Press Corps</small>'),
('연합뉴스TV 영상취재부 (오디오맨)','Yonhap News TV<small>Audio Assistant, Video News Department</small>'),
('신JLPT N1','JLPT N1 (Japanese)'),('신HSK 6급','HSK Level 6 (Chinese)'),('OPIc 영어 AL','OPIc AL (English)'),
('SKKU GAMES WEEK 총괄','SKKU GAMES WEEK<small>General Director</small>'),
('''국내외 게임 연구자 및 산업 전문가 초청 국제 컨퍼런스 <strong class="hl">'SKKU GAMES WEEK'</strong> 기획·운영''','''Planned and ran <strong class="hl">'SKKU GAMES WEEK'</strong>, an international conference inviting game researchers and industry experts from Korea and abroad'''),
('강연, 라운드테이블, 워크숍 등 프로그램 구성 및 운영','Designed and ran the program: talks, roundtables, and workshops'),
('미국·덴마크·일본 등 해외 연사 커뮤니케이션, 일정 조율','Handled communication and scheduling with speakers from the US, Denmark, Japan, and more'),
('게임디자인학과 학생회장으로서 행사 전반 운영 및 관계자 간 협업 조율','As student president of the Dept. of Game Design, led overall operations and coordinated collaboration among stakeholders'),
('<span class="sr">구분</span>','<span class="sr">Category</span>'),
('>참가자<','>Attendees<'),('>해외 연사<','>International speakers<'),('>총 연사<','>Total speakers<'),
('alt="SKKU GAMES WEEK 2025 무대 위 연사들"','alt="Speakers on stage at SKKU GAMES WEEK 2025"'),
('alt="RITEC x Games for Change 워크숍 단체 사진"','alt="Group photo at the RITEC x Games for Change workshop"'),
('alt="SKKU GAMES WEEK 2026 연사 단체 사진"','alt="Group photo of speakers at SKKU GAMES WEEK 2026"'),
('행사 기획 · 테마 설정 · 프로그램 기획 · 해외 연사 조율 · 현장 운영까지','From planning and program design to speaker coordination and on‑site operations'),
('행사 테마 및 방향 구체화','Defined the event theme and direction'),
('연사 전문성 조사','Researched each speaker\'s expertise'),
('강연·라운드테이블·워크숍 프로그램 구성','Built the program of talks, roundtables, and workshops'),
('해외 연사 강연 주제·일정 조율','Coordinated talk topics and schedules with international speakers'),
('이메일·화상회의를 통한 협의','Discussions over email and video calls'),
('전체 타임테이블 확정','Finalized the full timetable'),
('행사 운영 및 현장 이슈 대응','Ran the event and handled on-site issues'),
('alt="해외 연사와 주고받은 일정 조율 이메일"','alt="Scheduling emails exchanged with an international speaker"'),('일정 조율 E-mail','Scheduling by email'),
('alt="프로그램 구성 관련 화상회의 화면"','alt="Video call about the program"'),('프로그램 구성 관련 Zoom','Program planning on Zoom'),
('alt="현장 운영 중 메신저 대응 화면"','alt="Messenger thread during on-site operations"'),('현장 운영 대응','On-site response'),
('alt="행사 타임테이블"','alt="Event timetable"'),('행사 타임 테이블','Event timetable'),
('침상안정 환자의 재활운동을 돕기 위해<br><strong class="hl hl--soft">서울아산병원-UNIST-성균관대학교</strong>가 공동 연구중인 재활 게임 프로젝트','A rehabilitation game for patients on bed rest,<br>jointly researched by <strong class="hl hl--soft">Asan Medical Center, UNIST, and Sungkyunkwan University</strong>'),
('<strong class="hl hl--soft">메인 기획자 및 PM</strong>으로 참여. 의료진과 개발 구성원 사이의 커뮤니케이션 담당.<br>게임 기획, 일정 조율, 연구행정 및 정기회의 등 프로젝트 관리','<strong class="hl hl--soft">Lead game designer and PM.</strong> In charge of communication between medical staff and the development team.<br>Managed the project: game design, scheduling, research administration, and regular meetings'),
('alt="Rehabit: Swim 타이틀 화면"','alt="Rehabit: Swim title screen"'),('alt="Rehabit: Swim 플레이 화면"','alt="Rehabit: Swim gameplay screen"'),
("각 기관의 요구사항을 '게임'이라는 언어에 맞게 번역","Translating each institution's requirements into the language of 'games'"),
('alt="서울아산병원"','alt="Asan Medical Center"'),('alt="성균관대학교"','alt="Sungkyunkwan University"'),
('연구책임기관','Lead research institution'),('의료적 요구사항','Medical requirements'),('운동 및 임상 효과 확보','Secure exercise and clinical effect'),
('처방 횟수 및 강도 준수','Follow prescribed repetitions and intensity'),('부정확한 동작 방지','Prevent inaccurate movements'),('운동량 확보','Ensure enough exercise volume'),
('센서 개발','Sensor development'),('기술적 요구사항','Technical requirements'),('센서 로직 및 측정 정확도 구현','Implement sensor logic and measurement accuracy'),
('IMU 센서 로직 개발','Develop IMU sensor logic'),('센서 정확도, 판정 기준 구현','Implement sensor accuracy and judgment criteria'),
('게임 제작','Game development'),('게임적 요구사항','Game requirements'),('재미를 통한 지속적 플레이 유도','Sustain play through fun'),
('재미와 참여도 유지','Keep it fun and engaging'),('성취감 제공','Give a sense of achievement'),('지루하지 않은 게임 플레이','Gameplay that never gets boring'),
('<span class="hub__name">김병준</span>','<span class="hub__name">ByungJoon Kim</span>'),
('각 기관의 요구사항 정리하여 게임 시스템 기획 · 프로젝트 관리(성균관대학교)',"Turned each institution's requirements into game system design · Project management (SKKU)"),
('서울아산병원 및 UNIST의 요구사항 정리','Organized the requirements of Asan Medical Center and UNIST'),
('영역별 요구사항을 성균관대 팀에게 전달<br>게임 기획상 제약사항은 아산병원에게 전달','Relayed each domain\'s requirements to the SKKU team<br>Relayed game design constraints to Asan Medical Center'),
('정기 회의 발표 담당 및 빌드 일정 관리<br>프로젝트 관리','Presented at regular meetings and managed build schedules<br>Project management'),
('>상황<','>Situation<'),('>고려한 점<','>Considerations<'),('>해결<','>Solution<'),
('환자마다 가동 범위 등 상태가 다름','Each patient\'s condition, such as range of motion, is different'),
('고정 Threshold 사용 불가, 운동하며 지치는 점 고려','A fixed threshold would not work; patients also tire as they exercise'),
('적응형 Threshold 적용, 환자 상태에 따른 운동 범위 최적화','Applied an adaptive threshold that optimizes the exercise range to the patient\'s condition'),
('부정확한 자세 인정 여부','Whether to accept inaccurate postures'),
('Sense of Control을 위해 Game Feedback은 제공','Game feedback is still needed for a sense of control'),
('운동 효과를 충족하는 동작만 인정하고 Game Feedback을 통해 차별화','Count only movements that meet the exercise goal, and differentiate through game feedback'),
('alt="GOOD 판정 인게임 화면"','alt="In-game screen with a GOOD judgment"'),('alt="PERFECT 판정 인게임 화면"','alt="In-game screen with a PERFECT judgment"'),
('인게임 스크린샷 예시','In-game screenshots'),
('플레이어의 동작 크기에 따라서 각 판정이 결정(PERFECT, GOOD, BAD)되고 해당 판정에 따라 연출이 달라짐.','The size of the player\'s movement determines the judgment (PERFECT, GOOD, BAD), and the on-screen feedback changes with it.'),
('BAD 판정의 움직임은 이동하는 것처럼 보이지만 기존에 설정된 이동 값의 1/4만 이동하므로 더 정확한 동작을 할 수 있도록 자연스럽게 유도하는 것이 목적임.','A BAD movement still appears to move the character, but only by a quarter of the set distance, naturally nudging the player toward more accurate movements.'),
('게임의 INTERACTION을 통한 치료·재활 경험을 새롭게 설계 및 연구','Designing and researching new therapy and rehabilitation experiences through game INTERACTION'),
('논문 첫 페이지 (새 창에서 논문 열기)','paper, first page (opens the paper in a new tab)'),
('오프라인 MBCT의 치료 원리를 어떻게 디지털 환경에서 재구성할 것인가?','How can the therapeutic principles of in-person MBCT be rebuilt in a digital environment?'),
('MBCT 8회기의 핵심 원리를 분석해 명상·탈중심화 과정을 게임 매커니즘으로 재구성','Analyzed the core principles of the eight MBCT sessions and rebuilt meditation and decentering as game mechanics'),
("'마음챙김'의 알아차림을 어떻게 게임적 인터랙션으로 구현할 것인가?","How can the awareness of 'mindfulness' be realized as game interaction?"),
('지도자-수행자 응시·끄덕임 기반의 상호작용을 게임화','Gamified the gaze- and nod-based interaction between instructor and practitioner'),
('재활 처방과 환자의 플레이 경험을 어떻게 게임 시스템으로 충족시킬 것인가?','How can a game system satisfy both the rehabilitation prescription and the patient\'s play experience?'),
('운동 처방 및 개인별 수행능력을 게임의 목표·진행·피드백 시스템으로 변환','Converted exercise prescriptions and individual ability into the game\'s goal, progression, and feedback systems'),
('치료·핵심 목적을 훼손하지 않으면서 이를 플레이어가 경험할 수 있는 시스템 및 Interaction으로 구체화하는 방법을 탐구.','Exploring how to turn therapeutic goals into systems and interactions players can experience, without compromising those goals.'),
('KCI 등재지 2편 및 ACM CHI PLAY 1편 (전편 1저자)','2 KCI-indexed journal papers and 1 ACM CHI PLAY paper (first author on all)'),
('alt="CHI PLAY 2026 현장에서 상장 두 장을 들고 있는 김병준과 팀원들"','alt="ByungJoon Kim holding two award certificates with teammates at CHI PLAY 2026"'),
('CHI PLAY 2026 수상','CHI PLAY 2026 Awards'),
('연합뉴스TV 영상취재부, KBS 보도국','Yonhap News TV · KBS News Division'),
('영상기자, 취재기자, 타사 오디오맨들과 소통 및 협업하며 현장 상황 및 맥락 파악','Read the situation and context on site by working with video journalists, reporters, and audio assistants from other outlets'),
('LIVE 혹은 혼잡한 취재 현장 속에서 돌발 상황 등 상황 대처 능력 함양','Learned to handle the unexpected during live broadcasts and in crowded news scenes'),
("'다 함께 뉴스를 만든다' 라는 생각으로 책임감을 가지고 취재 현장 보조 및 동행","Assisted and accompanied crews in the field with a sense of responsibility, believing that 'we make the news together'"),
('alt="연합뉴스TV 취재 현장"','alt="On assignment with Yonhap News TV"'),('연합뉴스TV 영상취재부<br>(사회부)','Yonhap News TV, Video News Dept.<br>(City desk)'),
('alt="KBS 국회 취재 현장"','alt="Covering the National Assembly with KBS"'),('KBS 보도국<br>(국회출입기자단)','KBS News Division<br>(National Assembly Press Corps)'),
('게임 행사 및 맥락을 고려한 한-일 커뮤니케이션 지원','Korean–Japanese communication support attuned to game events and their context'),
('해외 연사의 행사 일정 및 이동 지원, 강연 시 필요 사항 확인 후 조율','Supported international speakers\' schedules and travel, and checked and arranged what they needed for their talks'),
('통역 뿐 아니라 현장에서 발생하는 다른 요청과 일정 변화에 대응하여 원활한 행사 지원 및 운영','Beyond interpreting, responded to on-site requests and schedule changes to keep the event running smoothly'),
('alt="게임취업밤 커뮤니티 행사 통역 현장"','alt="Interpreting at the Game Insight Night community event"'),
('<strong>게임취업밤 커뮤니티 행사</strong><br>디스가이아 시리즈, 니이카와 소헤이<br>한-일 현장 통역 및 세션 진행 지원','<strong>Game Insight Night community event</strong><br>Sohei Niikawa, Disgaea series<br>On-site Korean–Japanese interpreting and session support'),
('alt="SKKU GAMES WEEK 행사 후 연사들과"','alt="With speakers after SKKU GAMES WEEK"'),
('<strong>SKKU GAMES WEEK 행사</strong><br>SQUARE ENIX 토키타 타카시, JOSHIBI KIRI<br>한-일 통역 및 연사 스케쥴 조율','<strong>SKKU GAMES WEEK</strong><br>Takashi Tokita (SQUARE ENIX)<br>KIRI (JOSHIBI)<br>Korean–Japanese interpreting and speaker scheduling'),
('</span> 김병준</p>','</span> ByungJoon Kim</p>'),('맨 위로 ↑','Back to top ↑'),
('aria-label="이미지 크게 보기"','aria-label="Enlarged image"'),('aria-label="닫기"','aria-label="Close"'),
]
ko=h
a='      <a href="#other"><span>04</span>Other</a>\n'
assert a in ko
ko=ko.replace(a,a+'      <a class="nav__lang" href="en/" lang="en" hreflang="en">EN</a>\n') if 'nav__lang' not in ko else ko
if 'hreflang="en" href' not in ko:
    ko=ko.replace('  <link rel="preconnect"','  <link rel="alternate" hreflang="en" href="en/">\n  <link rel="preconnect"',1)
open('index.html','w').write(ko)
e=ko
for k,v in T:
    assert k in e,k; e=e.replace(k,v)
e=e.replace('<a class="nav__lang" href="en/" lang="en" hreflang="en">EN</a>','<a class="nav__lang" href="../" lang="ko" hreflang="ko">KO</a>')
e=e.replace('<link rel="alternate" hreflang="en" href="en/">','<link rel="alternate" hreflang="ko" href="../">')
e=e.replace('"assets/','"../assets/')
OG='https://fuss95.github.io/portfolio/'
e=e.replace('  <meta property="og:type" content="website">','  <meta property="og:type" content="website">\n  <meta property="og:url" content="'+OG+'en/">\n  <meta property="og:image" content="'+OG+'assets/img/og-en.png">\n  <meta property="og:image:width" content="1200">\n  <meta property="og:image:height" content="630">\n  <meta name="twitter:card" content="summary_large_image">')
assert 'og:image' in e
left=[l for l in e.split('\n') if re.search('[가-힣]',l)]
print(len(left)); [print(l.strip()[:200]) for l in left]
import os; os.makedirs('en',exist_ok=True); open('en/index.html','w').write(e)
