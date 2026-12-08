# Kiểm tra bàn giao

- Node 22.16.0: 11/11 unit tests passed (`unit_test_results.txt`).
- Kiểm tra syntax JS: passed; build asset presence: passed.
- Local server: HTTP 200 với curl; đã chạy CLI demo Fs 44.1 kHz, 1 s, seed 42, SNR -10 dB; WAV/ZIP được tạo, Python zipfile CRC test passed. `demo_run.txt` chứa kết quả thực tính.
- Chromium smoke test: chưa chạy tới UI, lỗi `net::ERR_BLOCKED_BY_ADMINISTRATOR` khi truy cập localhost và 127.0.0.1 (URLBlocklist của môi trường). Không xác nhận e2e/visual/mobile/PWA offline.
- Chưa build APK, AAB, IPA; chưa thử native plugins/thiết bị thật; chưa deploy public hoặc kiểm tra Docker. `DEPLOY_VI.md` có các bước thực hiện.
- Chưa xác thực bằng bản ghi UAV thực tế. Các kết quả demo là tín hiệu tổng hợp.
