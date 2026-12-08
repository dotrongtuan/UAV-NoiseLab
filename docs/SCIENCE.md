# Ghi chú mô hình & tính tái lập

## Nguồn và phạm vi
Hogstad, B. O.; Insausti, X.; Gutiérrez, C. A.; Pätzold, M., *A Linear Frequency Model of Ego-Noise of Unmanned Aerial Vehicles*, bản thảo `VTC-Spring25-Draft_v4-Part_1.pdf` người dùng cung cấp, trang 1–4. Phương trình (1)–(4) là nền tảng sinh tín hiệu; (5)–(7),(12),(16)–(19) là nền tảng phân tích STFT, chọn độ rộng Gaussian và nhiễu nền. Không có dữ liệu âm thanh gốc, tham số f_n,k_n chi tiết, hình 5–9 và phần tài liệu tham khảo; preset 11 chirp chỉ là minh họa, không phải tái lập thực nghiệm của tác giả.

## Bộ sinh tín hiệu

- `n_ego = n_s + n_b`; `n_s = sum c_n cos(phi_n)`, pha ban đầu uniform và RNG seed cố định.
- Với f(t)=f0+k*t, pha chính xác phi=theta+2*pi*(f0*t+k*t^2/2). Mã dùng tích phân hình thang mỗi mẫu và giữ pha liên tục; chính xác cho chirp tuyến tính, xấp xỉ ở điểm gãy hoặc phi tuyến. BPF=B*RPM/60 là mô hình vật lý đơn giản, không mô phỏng động lực học bay, khoảng cách nguồn âm, truyền âm hay mức SPL thực. Khi các rotor có RPM giống nhau, dùng một tập quỹ đạo hiệu dụng; khi bật spread, tạo các quỹ đạo theo mỗi rotor.
- Tỷ lệ tonalRatio chuẩn hóa RMS² từng thành phần trước phép cộng; với một hiện thực hữu hạn, tổng công suất còn chứa cross term. RMS tổng được chuẩn hóa tiếp. Biên độ tương đối, không phải Pa/dB SPL. Không giả thiết cả nhiễu tổng có phân bố Gaussian.
- Gaussian trắng dùng Box–Muller. Nhiễu có màu dùng FFT của Gaussian trắng, nhân sqrt(PSD đối xứng), IFFT và cắt đoạn từ tín hiệu dài hơn để giảm tác động vòng. PSD tương đối, có chuẩn hóa RMS mẫu. Pink/Brown giới hạn tại 20 Hz tránh kỳ dị DC. FFT shaping là mở rộng, không phải phương pháp Cholesky trong bài báo. Demo Cholesky sinh 512 mẫu từ hiệp phương sai Toeplitz, lấy IFFT của PSD đối xứng; ma trận đặc giới hạn 1024 mẫu. Nhiễu nền biến thiên dùng envelope tuyến tính. Không đảm bảo mô phỏng broadband không dừng thật.
- `y=s+n_ego`. Gain clean được tính sao cho SNR yêu cầu đạt chính xác trên đoạn float. Audio upload được decode bằng Web Audio (có thể resample theo AudioContext), downmix mono, cắt tối đa 20 s; resample windowed-sinc sau đó zero pad hoặc truncate. Âm tổng hợp mặc định là tone đa thành phần có envelope, không phải tiếng nói.

## Phân tích
- FFT radix-2; PSD Welch one-sided có hiệu chỉnh năng lượng cửa sổ, đơn vị amplitude²/Hz. dB tương đối với 1 unit²/Hz. FFT magnitude dùng đoạn đầu tối đa 65536 mẫu; đồ thị rút gọn hiển thị đỉnh mỗi nhóm bin. ACF chuẩn hóa, chỉ tính đoạn đầu tối đa 65536 mẫu, không phải ACF biến thiên thời gian. RMS cục bộ 100 ms.
- STFT center padding, Hann/Gaussian/rectangular; ISTFT overlap-add chuẩn hóa theo tổng bình phương cửa sổ. Không dùng công thức dạng đóng (8)–(15) chưa kiểm chứng của bản thảo. Gaussian tối ưu sigma=1/sqrt(2*pi*max|k|), chọn FFT gần 6*sigma*Fs và giới hạn tập 256..4096; đây là xấp xỉ cửa sổ hữu hạn. Không dùng reassignment.
- Notch là mask mềm Gaussian theo bin STFT; tracking practical dùng đỉnh cục bộ mỗi frame, không phải bộ lọc IIR thích nghi. Oracle dùng quỹ đạo thật của mô phỏng. Wiener gain G=clip(1-Pnoise/Pmix,0.05,1); subtraction G=sqrt(clip(1-1.5*Pnoise/Pmix,0.01,1)). Practical PSD lấy trung bình 15% frame ít năng lượng nhất; oracle PSD lấy từ ego-noise toàn đoạn. Oracle không biết tín hiệu clean khi lọc nhưng có thông tin nhiễu lý tưởng. Không hứa phương pháp nào luôn tốt hơn.
- SNR in/out được tính từ ||s||²/||y-s||² và ||s||²/||s_hat-s||²; SI-SDR dùng phép chiếu s_hat lên s, MSE/RMSE theo sai số waveform. Không tính metric tham chiếu khi thiếu clean. ms là thời gian chạy local gồm chuẩn bị và khử nhiễu, không đo độ trễ thời gian thực.
- Hiệu chỉnh PSD trung vị 7 bin của Welch, phát hiện đỉnh PSD toàn đoạn; không tách các chirp tự động. Đối chiếu chỉ đo PSD/RMS, không khẳng định khớp quỹ đạo hay phân bố đầy đủ. Cần file noise-only, mức âm chuẩn hóa, cấu hình tương đồng và tập kiểm chứng độc lập. Cần lặp nhiều seed và kịch bản trước khi kết luận khoa học.
- WAV PCM16 dùng cùng gain trên tất cả tín hiệu một thí nghiệm/mẫu; giữ SNR trong sai số lượng tử hóa. Seed, cấu hình và bản ghi đầu vào giống nhau giúp tái lập trong cùng engine; thời gian xử lý và sai số số học có thể khác giữa thiết bị. Dataset không tự chia train/test vì các mẫu có thể dùng cùng clean. Chia theo người nói/nguồn sạch và kịch bản độc lập.

## Phạm vi chưa triển khai
- Mô hình hiệp phương sai không gian đa microphone, beamforming, DOA, mô phỏng động lực học/âm học vật lý đầy đủ.
- LMS/NLMS/RLS với kênh tham chiếu, thuật toán AI, huấn luyện AI, plugin Python, PESQ/STOI, reassigned spectrogram, closed-form STFT, ACF time-varying, MAT/NPZ/XLSX/SVG/PDF report, đa ngôn ngữ, lưu lịch sử nhiều dự án, tài khoản/backend đồng bộ, batch lớn/Monte Carlo phân tán.
- Đây là lộ trình tiếp theo, không phải các chức năng đã sẵn có. Muốn triển khai đa microphone cần mô hình truyền âm, geometry, covariance, delay và nguồn tham chiếu phù hợp; muốn xác nhận tái tạo thực tế cần dữ liệu thực nghiệm.
