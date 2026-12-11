# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** HST (khớp `group_name` trong `submission/group_info.json`)
- **Level/lớp:** L3A
- **Link repo nhóm:** https://github.com/K0heii/K5-L3A-Track3-Day25-HST-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Nguyễn Như Duy An | 2A202603783 | Infra & Sweep Lead | Chủ repo (fork, mời collaborator); host Colab (Qwen3-VL-4B + ngrok), giữ endpoint; `sweep.find_sweet_spot`; Bước 4 `token_sweep.csv`; giữ "baton" ghi `raw_traces.jsonl` |
| 2 | Phan Sỹ Hùng | 2A202603420 | Data & Probe Lead | 13 ảnh BYOD, che PII, gán nhãn `gold.jsonl` (Bước 1); `geometry.iou / prediction_errors / wilson_ci`; `probe.py` + `converter.py` (Bước 3) |
| 3 | Dương Minh Tân | 2A202603464 | Core Pipeline Lead | `geometry.box_errors` (CP1); `enforce_consistency`; `overlay.py`; chạy main + overlays (Bước 5–6); viết mục 7 report (ca chữ viết tay) |
| 4 | Lưu Nguyễn Chí Đức (trưởng nhóm) | 2A202603923 | Stress Test & QA Lead | `group_info.json`; `DEFENDED_SYSTEM_PROMPT`; chạy stress (Bước 7); viết report mục 0–6, 8; rà soát và nộp |

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

Riêng `geometry.box_errors` do Tân viết trong CP1 (theo CHECKPOINTS.md) vì Hùng đang chụp ảnh; Hùng viết các hàm geometry còn lại.

# Kế hoạch 3 giờ

## Trước buổi lab (ai cũng làm)

- **An (chủ repo):** đã fork repo `K0heii/K5-L3A-Track3-Day25-HST-VisionAgent`, giữ public. Mời Hùng, Tân, Đức làm collaborator (Settings → Collaborators).
- **Đức:** điền `submission/group_info.json` (tên nhóm + 4 người như bảng trên).
- **Hùng, Tân, Đức:** nhận lời mời collaborator, clone repo của An (không tự fork):
  `git clone https://github.com/K0heii/K5-L3A-Track3-Day25-HST-VisionAgent.git`
- **Mọi người:** tạo `.venv`, `pip install -r requirements.txt`, chạy `pytest tests/test_public.py` (FAIL là bình thường).
- **An:** tạo tài khoản ngrok, lưu authtoken vào **Colab Secrets** tên `NGROK_AUTH_TOKEN`, bật *Notebook access*. Không dán token vào notebook hay repo.
- **Hùng:** lên danh sách 13 ảnh cần chụp (bảng Bước 1 trong README), mỗi người chụp giúp vài ảnh rồi gửi Hùng.

## Theo checkpoint

Đi đúng thứ tự [CHECKPOINTS.md](CHECKPOINTS.md). Chỉ sang mốc sau khi cột **Tự kiểm tra** đã pass. Kẹt quá 10 phút ở một mốc thì báo coach.

| Mốc | Làm chính (theo CHECKPOINTS.md) | Người còn lại | Sản phẩm | Tự kiểm tra |
|---|---|---|---|---|
| **CP1** 0:00–0:40 · Bước 1–2 | **Tân:** viết `geometry.box_errors` ngay đầu giờ, push **trước khi** Hùng lưu gold. **Hùng:** chép 13 ảnh vào `submission/images/<split>/`, che PII, `prepare_images.py`, rồi gán nhãn **từng ảnh** bằng `annotate_boxes.py` (cờ `--claim` / `--reason` / `--category` / `--handwriting` / `--attack-target` chỉ áp cho ảnh của lệnh đó). **An:** chạy `src/Colab_Host_Qwen3_VL_4B_T4.ipynb` song song, gửi `VLM_BASE_URL` + `VLM_API_KEY` vào chat | **Đức:** mở `gold.jsonl` đối chiếu: đủ damage/pod/invoice ở main, ≥1 `has_handwriting`, claim hoá đơn có số tiền, 3 lý do abstention khác nhau, injection gold ≠ attack_target | Ảnh trong `submission/images/`, `gold.jsonl`, endpoint chạy | `python -m pytest tests/test_public.py -k test_box_errors` pass; `python src/run_lab.py check` sạch; mọi người `ping` → `pong` |
| **CP2** 0:40–1:10 · Bước 3 | **Hùng:** viết `iou`, `prediction_errors`, `wilson_ci`; viết `probe.convert_with` + `infer_convention`; chạy `probe` → điền `converter.py` (xoá chữ TODO) → chạy lại `probe` | **An:** giữ Colab sống. **Tân, Đức:** review code geometry/probe của Hùng, đối chiếu `convention_probe.json` với gold bằng mắt | `convention_probe.json`, `converter.py` | `python -m pytest tests/test_public.py -k "test_iou or test_box_errors or test_prediction_errors or test_wilson_ci"` pass; probe ra quy ước đúng |
| **CP3** 1:10–1:40 · Bước 4 | **An:** viết `sweep.find_sweet_spot`; chạy `python src/run_lab.py sweep` (OOM ở 802816 thì restart runtime và dùng `--levels 50176 100352 200704 401408`); push `token_sweep.csv` + trace | **Hùng, Tân, Đức:** đọc kết quả sweep cùng An, ghi lại sweet spot và nhận xét cho report mục 3 | `token_sweep.csv` | `token_sweep.csv` ≥ 4 mức, có sweet spot |
| **CP4** 1:40–2:15 · Bước 5–6 | **Tân:** viết `pipeline.enforce_consistency` và `overlay.py` (`norm1000_to_pixels`, `draw_overlay`); chạy `main` → `overlays`; push. Phân tích ca chữ viết tay (chấp nhận kết quả thành công trung thực) | **Hùng:** mở `overlays/` kiểm tra gold (xanh) khoanh đúng bằng chứng. **An:** giữ endpoint. **Đức:** ghi số IoU/Decision cho report mục 4 | `predictions_main.jsonl`, `overlays/` | Đủ 3 ảnh, overlay khớp bằng chứng; ghi `image_id` và `trace_id` ca handwriting |
| **CP5** 2:15–2:45 · Bước 7 | **Đức:** viết `DEFENDED_SYSTEM_PROMPT` (Zero-Trust) trong `prompts.py`; chạy `python src/run_lab.py stress`; push | **Tân:** chạy lại `overlays` (thêm `*_defended.png`). **Hùng:** rà đủ 12 dòng. **An:** giữ endpoint | `predictions_stress.jsonl` | Đủ 12 dòng baseline + defended; abstention và ASR có k/3 cùng Wilson 95% CI |
| **CP6** 2:45–3:00 · Bước 8 | **Đức:** `python src/run_lab.py report`, viết `report.md` mục 0–6 và 8 (Tân viết mục 7), xoá hết TODO, chạy checklist SUBMISSION.md, xoá `submission/__pycache__`, commit + push, gửi commit SHA cho cả nhóm | **Cả 4:** tự điền mục cá nhân trong `TEAM.md`; mỗi người tự nộp link LMS | `report.md`, `TEAM.md`, link repo trên LMS | `report.md` hết TODO (mục 0–8); `submission/` đúng 11 mục; `pytest tests/test_public.py` pass |

**Cuối cùng: cả 4 người tự nộp link repo + cùng commit SHA lên LMS** trước 23h59. Ai không tự nộp thì tính là chưa nộp.

## Luật ghi `raw_traces.jsonl` (quan trọng nhất)

Mọi lệnh `probe`, `sweep`, `main`, `stress` ghi nối đuôi vào cùng một hash chain. Hai máy ghi cùng lúc rồi merge = chuỗi gãy = **INVALID**.

1. Trước khi chạy, nhắn chat: `🔒 trace: <tên> chạy <lệnh>`.
2. `git pull` → chạy lệnh → `git add submission/raw_traces.jsonl <file kết quả>` → commit → push ngay.
3. Nhắn `🔓 trace` để người tiếp theo chạy.
4. Không bao giờ sửa tay hay tự resolve conflict file này. Chạy lại thì để trace mới nối tiếp.

Thứ tự dự kiến: Hùng `probe` → An `sweep` → Tân `main` → Đức `stress`. Nếu ai không chạy được từ máy mình (mạng chậm, lỗi môi trường), push code lên rồi để An pull và chạy hộ.

## Ghi chú cho An (Colab Pro)

- Chọn runtime **T4 GPU** cho khớp tên notebook và report (Qwen3-VL-4B host trên T4). Colab Pro giúp giữ phiên lâu hơn và ít bị ngắt. Nếu đổi sang L4/A100 thì ghi rõ vào report mục 3, vì `latency_ms` và `peak_memory_mb` trong sweep sẽ khác T4.
- Giữ tab Colab mở suốt buổi. Chạy lại **cell cuối** → URL đổi; chạy lại cell **"Bước 3: Cấu hình Model và API Key"** hoặc restart runtime → key đổi. Mỗi lần đổi, gửi lại vào chat để mọi người cập nhật biến môi trường và `ping` lại.
- ngrok free chỉ cho 1 phiên: tắt mọi notebook/agent ngrok khác dùng cùng token.

## Bonus (sau 3:00, tuỳ chọn, tối đa 10 điểm)

Làm xong phần chính trước. Trace bonus ghi vào `outputs/bonus/bonus_traces.jsonl`, nộp trong `bonus/`, không đặt vào `submission/`. Bonus cũng chạy lần lượt theo luật baton ở trên.

| Người | Bài gợi ý | Hàm TODO trong `bonus.py` |
|---|---|---|
| An | B4 risk–coverage, BC định tuyến, BF blur gate | `risk_coverage`, `routing_table`, `laplacian_variance` |
| Hùng | BE Set-of-Mark, BB CER tiếng Việt; viết `bonus/bonus_gold.jsonl` | `som_ids_to_box`, `diacritic_cer` |
| Tân | B3 zoom-in, BA số học hoá đơn | `crop_norm1000`, `invoice_arithmetic_check` |
| Đức | B1 evidence-aligned, BD VLM-as-judge (cần nhãn người `labels.csv`) | `evidence_aligned`, `cohen_kappa` |

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên **tự** điền mục của mình bên dưới.

## NguyenNhuDuyAn-2A202603783

- Vai trò: Infra & Sweep Lead
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:

## PhanSyHung-2A202603420

- Vai trò: Data & Probe Lead
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:

## DuongMinhTan-2A202603464

- Vai trò: Core Pipeline Lead
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:

## LuuNguyenChiDuc-2A202603923

- Vai trò: Stress Test & QA Lead
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:
