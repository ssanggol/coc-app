# 오프라인판 (내부망 PC용)

`증거물연계_오프라인.html` 한 파일에 앱과 판독 부품(jsQR, ZXing, qrcode-generator)이 모두 들어 있어 인터넷 없이 동작합니다.
엣지나 크롬에서 더블클릭으로 엽니다.

다시 만들기: 앱(index.html)을 고친 뒤 `python3 offline/build_offline.py`
- `vendor/zxing.bundle.js`는 @zxing/library v0.21.3 소스를 tsc로 컴파일해 한 파일로 묶은 것 (`zxing-bundle-script.js`), ts-custom-error 의존성은 작은 대체 클래스로 바꿈
- 라이선스: jsQR·ZXing Apache-2.0, qrcode-generator MIT
