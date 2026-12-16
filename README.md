# Portfolio

김병준 포트폴리오 웹사이트. 빌드 과정이 없는 정적 사이트입니다.

```
index.html            본문 (섹션별 내용은 여기서 수정)
assets/css/style.css  스타일
assets/js/main.js     메뉴, 스크롤 효과, 이미지 확대
assets/img/           사진·스크린샷·로고
```

## 로컬에서 보기

```sh
python3 -m http.server 8000
# http://localhost:8000
```

## 배포

`main` 브랜치에 push하면 GitHub Pages가 저장소 루트를 그대로 배포합니다.
(Settings → Pages → Source: Deploy from a branch, `main` / root)
