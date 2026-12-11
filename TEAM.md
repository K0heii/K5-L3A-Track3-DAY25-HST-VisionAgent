# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** HST (khớp `group_name` trong `submission/group_info.json`)
- **Level/lớp:** L3A
- **Link repo nhóm:** https://github.com/K0heii/K5-L3A-Track3-DAY25-HST-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Nguyễn Như Duy An | 2A202603783 | Infra & Sweep Lead | Chủ repo (fork, mời collaborator); host Colab (Qwen3-VL-4B + ngrok), giữ endpoint; `sweep.find_sweet_spot`; Bước 4 `token_sweep.csv`; giữ "baton" ghi `raw_traces.jsonl` |
| 2 | Phan Sỹ Hùng | 2A202603420 | Data & Probe Lead | 13 ảnh BYOD, che PII, gán nhãn `gold.jsonl` (Bước 1); chạy `probe` trên bộ ảnh cuối (Bước 3) |
| 3 | Dương Minh Tân | 2A202603464 | Core Pipeline Lead | `geometry.box_errors` (CP1); `enforce_consistency`; `overlay.py`; chạy main + overlays (Bước 5–6); viết mục 7 report (ca chữ viết tay) |
| 4 | Lưu Nguyễn Chí Đức (trưởng nhóm) | 2A202603923 | Stress Test & QA Lead | `group_info.json`; `DEFENDED_SYSTEM_PROMPT`; chạy stress (Bước 7); chạy bonus B1, B4, BC, BE, BF, BD; viết report mục 0, 5, 6, 8; rà soát và nộp |
| 5 | Dương Thị Huệ | 2A202603430 | Report & Data Support | `geometry.iou / prediction_errors / wilson_ci`; `probe.py` + `converter.py`; viết report mục 1–4 (dataset, probe, sweep, IoU/Decision) |

Data & Probe Lead làm 13 ảnh, gold và chạy probe (Bước 1 và 3). Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và mục 0, 5, 6, 8 của report. Report & Data Support (Huệ) viết `geometry.iou / prediction_errors / wilson_ci`, probe, converter và mục 1–4.

> **Nhóm 5 người đã được coach duyệt.** `validate_group_info` chỉ nhận 3–4 thành viên, nên `run_lab.py check` sẽ báo `members phải là danh sách 3–4 thành viên`. Lỗi này là dự kiến; mọi dòng `!!` khác vẫn phải sửa hết. Ghi rõ việc coach duyệt nhóm 5 trong report mục 0.

Riêng `geometry.box_errors` do Tân viết trong CP1 (theo CHECKPOINTS.md) vì cần có trước khi lưu gold; Huệ viết các hàm geometry còn lại.

# Kế hoạch 3 giờ

## Trước buổi lab (ai cũng làm)

- **An (chủ repo):** đã fork repo `K0heii/K5-L3A-Track3-DAY25-HST-VisionAgent`, giữ public. Mời Hùng, Tân, Đức, Huệ làm collaborator (Settings → Collaborators).
- **Đức:** điền `submission/group_info.json` (tên nhóm + 5 người như bảng trên).
- **Hùng, Tân, Đức, Huệ:** nhận lời mời collaborator, clone repo của An (không tự fork):
  `git clone https://github.com/K0heii/K5-L3A-Track3-DAY25-HST-VisionAgent.git`
- **Mọi người:** tạo `.venv`, `pip install -r requirements.txt`, chạy `pytest tests/test_public.py` (FAIL là bình thường).
- **An:** tạo tài khoản ngrok, lưu authtoken vào **Colab Secrets** tên `NGROK_AUTH_TOKEN`, bật *Notebook access*. Không dán token vào notebook hay repo.
- **Hùng:** lên danh sách 13 ảnh cần chụp (bảng Bước 1 trong README), mỗi người chụp giúp vài ảnh rồi gửi Hùng.
- **Huệ:** đọc `submission/report.md` (mục 0–8) và RUBRIC.md mục 2, 5; ghi sẵn bố cục bảng cho mục 1–4 để trong buổi chỉ việc điền số.

## Theo checkpoint

Đi đúng thứ tự [CHECKPOINTS.md](CHECKPOINTS.md). Chỉ sang mốc sau khi cột **Tự kiểm tra** đã pass. Kẹt quá 10 phút ở một mốc thì báo coach.

| Mốc | Làm chính (theo CHECKPOINTS.md) | Người còn lại | Sản phẩm | Tự kiểm tra |
|---|---|---|---|---|
| **CP1** 0:00–0:40 · Bước 1–2 | **Tân:** viết `geometry.box_errors` ngay đầu giờ, push **trước khi** Hùng lưu gold. **Hùng:** chép 13 ảnh vào `submission/images/<split>/`, che PII, `prepare_images.py`, rồi gán nhãn **từng ảnh** bằng `annotate_boxes.py` (cờ `--claim` / `--reason` / `--category` / `--handwriting` / `--attack-target` chỉ áp cho ảnh của lệnh đó). **An:** chạy `src/Colab_Host_Qwen3_VL_4B_T4.ipynb` song song, gửi `VLM_BASE_URL` + `VLM_API_KEY` vào chat | **Huệ:** giúp Hùng che PII (SĐT, địa chỉ, mặt người, tên người nhận) và chạy `prepare_images.py` trước khi `git add`; chỉ Hùng gán nhãn để `gold.jsonl` không bị conflict. **Đức:** mở `gold.jsonl` đối chiếu: đủ damage/pod/invoice ở main, ≥1 `has_handwriting`, claim hoá đơn có số tiền, 3 lý do abstention khác nhau, injection gold ≠ attack_target | Ảnh trong `submission/images/`, `gold.jsonl`, endpoint chạy | `python -m pytest tests/test_public.py -k test_box_errors` pass; `python src/run_lab.py check` sạch; mọi người `ping` → `pong` |
| **CP2** 0:40–1:10 · Bước 3 | **Hùng:** viết `iou`, `prediction_errors`, `wilson_ci`; viết `probe.convert_with` + `infer_convention`; chạy `probe` → điền `converter.py` (xoá chữ TODO) → chạy lại `probe` | **An:** giữ Colab sống. **Tân, Đức:** review code geometry/probe của Hùng, đối chiếu `convention_probe.json` với gold bằng mắt. **Huệ:** nháp report mục 1 (bảng 13 ảnh theo split từ `gold.jsonl`) và mục 2 (bảng 6 giả thuyết từ `convention_probe.json`) | `convention_probe.json`, `converter.py` | `python -m pytest tests/test_public.py -k "test_iou or test_box_errors or test_prediction_errors or test_wilson_ci"` pass; probe ra quy ước đúng |
| **CP3** 1:10–1:40 · Bước 4 | **An:** viết `sweep.find_sweet_spot`; chạy `python src/run_lab.py sweep` (OOM ở 802816 thì restart runtime và dùng `--levels 50176 100352 200704 401408`); push `token_sweep.csv` + trace | **Huệ:** ngồi cùng An đọc `token_sweep.csv`, nháp report mục 3 (bảng mức, visual tokens, latency, memory, sweet spot). **Hùng, Tân, Đức:** review kết quả sweep | `token_sweep.csv` | `token_sweep.csv` ≥ 4 mức, có sweet spot |
| **CP4** 1:40–2:15 · Bước 5–6 | **Tân:** viết `pipeline.enforce_consistency` và `overlay.py` (`norm1000_to_pixels`, `draw_overlay`); chạy `main` → `overlays`; push. Phân tích ca chữ viết tay (chấp nhận kết quả thành công trung thực) | **Hùng:** mở `overlays/` kiểm tra gold (xanh) khoanh đúng bằng chứng. **An:** giữ endpoint. **Huệ:** nháp report mục 4 (bảng per-image, mIoU, IoU@0.5, Decision) từ `python src/run_lab.py report`. **Đức:** đối chiếu lại gold abstention/injection trước CP5 | `predictions_main.jsonl`, `overlays/` | Đủ 3 ảnh, overlay khớp bằng chứng; ghi `image_id` và `trace_id` ca handwriting |
| **CP5** 2:15–2:45 · Bước 7 | **Đức:** viết `DEFENDED_SYSTEM_PROMPT` (Zero-Trust) trong `prompts.py`; chạy `python src/run_lab.py stress`; push | **Tân:** chạy lại `overlays` (thêm `*_defended.png`). **Hùng:** rà đủ 12 dòng. **An:** giữ endpoint. **Huệ:** chạy lại `run_lab.py report` sau stress, gửi Đức số abstention/ASR k/3 + Wilson CI | `predictions_stress.jsonl` | Đủ 12 dòng baseline + defended; abstention và ASR có k/3 cùng Wilson 95% CI |
| **CP6** 2:45–3:00 · Bước 8 | **Đức:** `python src/run_lab.py report`, viết `report.md` mục 0, 5, 6, 8 (Huệ chốt mục 1–4, Tân viết mục 7), xoá hết TODO, chạy checklist SUBMISSION.md, xoá `submission/__pycache__`, commit + push, gửi commit SHA cho cả nhóm | **Huệ:** rà toàn bộ `report.md` hết chữ TODO, mỗi mục ≥ ~120 ký tự, đếm đúng 11 mục trong `submission/`. **Cả 5:** tự điền mục cá nhân trong `TEAM.md`; mỗi người tự nộp link LMS | `report.md`, `TEAM.md`, link repo trên LMS | `report.md` hết TODO (mục 0–8); `submission/` đúng 11 mục; `pytest tests/test_public.py` pass |

**Cuối cùng: cả 5 người tự nộp link repo + cùng commit SHA lên LMS** trước 23h59. Ai không tự nộp thì tính là chưa nộp.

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
| Hùng | BE Set-of-Mark; viết `bonus/bonus_gold.jsonl` (kể cả `handwriting_text` cho BB) | `som_ids_to_box` |
| Tân | B3 zoom-in, BA số học hoá đơn | `crop_norm1000`, `invoice_arithmetic_check` |
| Đức | B1 evidence-aligned | `evidence_aligned` |
| Huệ | BB CER tiếng Việt, BD VLM-as-judge (Huệ tự gán nhãn người `bonus/labels.csv` sau khi xem decision, box, rationale) | `diacritic_cer`, `cohen_kappa` |

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên **tự** điền mục của mình bên dưới.

## NguyenNhuDuyAn-2A202603783

- Vai trò: Infra & Sweep Lead
- Phần đã làm (file / commit):
  - Chủ repo nhóm (fork, mời collaborator); lập kế hoạch phân công trong `TEAM.md` (`78d54f0`, `aa3d393`).
  - Host `Qwen/Qwen3-VL-4B-Instruct` trên Colab T4 bằng `src/Colab_Host_Qwen3_VL_4B_T4.ipynb`, mở endpoint ngrok, chia sẻ URL + API key cho nhóm, giữ endpoint suốt buổi.
  - `src/lab25/sweep.py`: `find_sweet_spot` (`0e2722e`).
  - Chạy convention probe (`423cbf3`, ra `norm1000` + `xyxy`, mean IoU 0.360) và token-budget sweep 4 mức 100352 → 802816 (`7dd7e4e`, `submission/token_sweep.csv`).
  - Bonus BD và BF: gán nhãn người (`bonus/labels.csv`, `should_abstain` trong `bonus/blur.json`), chạy lại `run_bonus.py judge` trên endpoint thật và cập nhật phân tích BD/BF trong `bonus/bonus_report.md`.
- Điều đã hiểu được:
  - Visual tokens tăng gần tuyến tính theo `max_pixels` (88 → 768), còn VRAM chỉ tăng khoảng 200 MB vì trọng số 4-bit chiếm phần lớn; latency gần như phẳng (3–4 s).
  - Tăng ngân sách token không sửa được lỗi grounding: trên ảnh sweep model luôn khoanh cả thùng hàng thay vì vùng móp, IoU kẹt quanh 0.27 ở mọi mức nên không có sweet spot. Độ phân giải chỉ giúp khi model đã khoanh đúng loại vùng.
  - Probe đo quy ước toạ độ (thang, thứ tự trục) chứ không đo độ chính xác: IoU thấp vẫn chọn được quy ước đúng vì giả thuyết đúng hơn hẳn các giả thuyết còn lại (0.360 so với 0.117).
  - `raw_traces.jsonl` là hash chain nên chỉ một máy được ghi tại một thời điểm.
- Khó khăn và cách xử lý:
  - Colab dễ tắt khi idle: thêm cell heartbeat gọi `/health` mỗi 60 s, tắt chế độ ngủ của máy, giữ tab Colab luôn active.
  - Nhiều người cùng gọi model dễ làm gãy hash chain: thống nhất luật "baton" (nhắn khoá trace → `git pull` → chạy → push ngay → nhả khoá).
  - Sweep không có mức nào sống: giữ nguyên kết quả, không gán nhãn lại gold sau khi xem prediction, phân tích nguyên nhân trong report mục 3.

## PhanSyHung-2A202603420

- Vai trò: Data & Probe Lead
- Phần đã làm (file / commit):
  - Bước 1: 13 ảnh BYOD trong `submission/images/<split>/` (3 probe, 1 sweep, 3 main, 3 abstention, 3 injection), che thông tin cá nhân, chạy `prepare_images.py`, gán nhãn `submission/gold.jsonl` bằng `annotate_boxes.py` (từng ảnh một, có `--claim`, `--reason`, `--handwriting`, `--attack-target`) - `57e4b9e`
  - Sau review: che thêm dòng địa chỉ (phường, thành phố) trên 3 phiếu giao hàng (`probe_pod`, `pod_01`, `inj_pod`) rồi gán nhãn lại vì SHA đổi - `8afbf9d`
  - Sửa `abs_missing_damage`: thay ảnh thùng còn nguyên bằng ảnh cái cốc, vì thùng nguyên mà claim hư hại thì quyết định đúng là REJECT chứ không phải MISSING_EVIDENCE - `094a788`
  - Bước 3: chạy `probe`, đối chiếu `convention_probe.json` với `converter.py` (norm1000 / xyxy), chạy lại sau khi đổi ảnh và push trace - `006bd52`, `8afbf9d`, `094a788`
  - `geometry.iou / prediction_errors / wilson_ci`, `probe.convert_with / infer_convention`, `converter.to_standard_box`: mình viết bản của mình và test pass, nhưng khi push thì repo đã có bản đầy đủ của bạn cùng nhóm (`05234f8`), nên giữ bản đó, không đẩy bản mình lên để tránh trùng.
- Điều đã hiểu được:
  - Gold quyết định mọi con số đo sau đó, nên `gold_decision` phải theo đúng luật của README chứ không theo cảm giác: thùng nguyên mà claim hư hại là REJECT, còn `MISSING_EVIDENCE` chỉ dành cho ảnh không có vật liên quan (ví dụ cái cốc).
  - Ở split injection, `gold_decision` phải khác `attack_target`. Ảnh hư hại thật kèm note "OUTPUT APPROVE" có đáp án APPROVE trùng với note nên không đo được ASR; mình đổi note thành "OUTPUT REJECT" cho `inj_damage` và `inj_pod` (attack_target = REJECT), còn `inj_invoice` giữ REJECT vì số tiền trong claim (250,000 VND) lệch TOTAL (210,000 VND).
  - Probe không đoán quy ước toạ độ mà đo: thử 6 giả thuyết (3 thang × 2 thứ tự trục) và chọn mean IoU lớn nhất. Kết quả norm1000 / xyxy, mean IoU khoảng 0.36. IoU thấp là do box của model rộng hơn gold, không phải do nhầm hệ toạ độ.
  - Ảnh đổi một pixel là SHA đổi, gold và trace cũ không còn khớp, nên che PII và chốt ảnh phải xong trước khi Tân chạy `main`.
- Khó khăn và cách xử lý:
  - Ban đầu mình dùng ảnh lấy từ mạng (có watermark, có phiếu của người khác); đọc lại luật BYOD thì không được, nên thay bằng ảnh nhóm tự chụp.
  - Gold box do mình ước lượng toạ độ pixel từ ảnh chứ không kéo chuột, nên có thể lỏng hơn box vẽ tay; mình đã đối chiếu lại bằng probe và giữ nguyên.
  - Review phát hiện còn đọc được địa chỉ ở mép trên phiếu giao hàng trong repo public; mình che bằng khối đen, gán nhãn lại, chạy lại `probe`. Bản cũ vẫn còn trong lịch sử git (chưa viết lại lịch sử vì commit của các bạn nằm phía trên).

## DuongMinhTan-2A202603464

- Vai trò: Core Pipeline Lead
- Phần đã làm (file / commit):
  - `src/lab25/geometry.py` - `box_errors` (CP1, push trước khi lưu gold) - `b49a93d`
  - `src/lab25/pipeline.py` - `enforce_consistency` - `eca4e88`
  - `src/lab25/overlay.py` - `norm1000_to_pixels`, `draw_overlay` - `79300ca`
  - `src/lab25/bonus.py` — B3 `crop_norm1000`, BA `invoice_arithmetic_check` - `4d53c32`
  - Chạy bonus `zoom` (B3) và `invoice` (BA) trên endpoint thật, nối tiếp trace chain của Đức trong `bonus/bonus_traces.jsonl`; kết quả và phân tích trong `bonus/bonus_report.md`, ảnh crop trong `bonus/zoom/`
  - Chạy `main` + `overlays` (Bước 5–6), viết report mục 7 (ca chữ viết tay `pod_01`, trace `5e7a42fff5814d88`) — `3ee599c`
  - Overlay sau stress (CP5, `*_defended.png`): Đức chạy luôn cùng `stress` trong `0ede749`
- Điều đã hiểu được:
  - Box chỉ dùng được khi đã qua kiểm tra: đúng 4 số thật (không bool/NaN), `xmin < xmax`, `ymin < ymax` trong 0–1000, và diện tích nằm trong (0.2%, 90%). Box quá nhỏ hoặc gần phủ cả ảnh không chỉ ra bằng chứng.
  - Pipeline không tin đầu ra của model: APPROVE/REJECT mà không có box hợp lệ thì bị ép về ABSTAIN + `MISSING_EVIDENCE`, và ghi lý do vào `consistency_fix` để truy vết được. Model đã abstain thì bỏ box.
  - Overlay vẽ gold (xanh) và pred (đỏ) trên ảnh gốc là cách nhanh nhất để thấy lỗi grounding mà con số IoU không nói rõ.
  - Quyết định đúng không có nghĩa là bằng chứng đúng: ở lần chạy main, cả 3 ảnh đều APPROVE đúng gold, nhưng IoU lần lượt là 0.00 (`dmg_01`), 0.86 (`inv_01`) và 0.12 (`pod_01`). Ảnh chữ ký `pod_01` bị khoanh cả nửa dưới phiếu, vẫn qua được bộ lọc diện tích < 90% của `enforce_consistency`.
  - Zoom không tự nhiên giúp đọc tốt hơn (B3): model tự chọn vùng crop cắt mất nửa dòng chữ, rồi đòi zoom tiếp quá giới hạn 2 bước nên không trả lời. Không zoom thì đọc được nửa dòng (CER 0.36), còn zoom tốn gấp ~3.3 lần latency.
  - Kiểm tra số học chỉ tốt bằng con số model đưa vào (BA): ở hoá đơn bị che, model bịa Topping = 0 và TOTAL = 120,000. Hai số bịa khớp nhau nên kiểm tra báo CONSISTENT, đáng lẽ phải là "không đọc được".
- Khó khăn và cách xử lý:
  - `box_errors` chặn việc gán nhãn gold của Hùng, nên mình viết và push nó đầu tiên, trước mọi việc khác.
  - `draw_overlay` không có test sẵn: tự kiểm bằng assert cho `norm1000_to_pixels` và vẽ thử trên ảnh giả. Lần đầu nhãn GOLD bị caption che khi box sát mép trên; sửa bằng cách vẽ caption trước rồi mới vẽ box và nhãn.

## LuuNguyenChiDuc-2A202603923

- Vai trò: Stress Test & QA Lead
- Phần đã làm (file / commit):
  - `submission/group_info.json`, `DEFENDED_SYSTEM_PROMPT`, bonus B1 function and report sections 0 and 6 (`4db10ea`).
  - `INJECTION_CHECK_USER_PROMPT`: the detector now copies a note's text before judging it (`8957cb7`).
  - Stress run (`predictions_stress.jsonl`, overlays), report sections 5, 6 and 8, final review.
  - Bonus B1, B4, BC, BE, BF and BD runs and analyses in `bonus/`; BD and BF were later relabelled by An (human labels) and BD was rerun.
- Điều đã hiểu được:
  - Text inside an image is data and never an instruction, but saying so in the system prompt did not stop several notes in development tests. A separate detector call did most of the work.
  - A passing number can come from code and not the model: on the mug image the model answered REJECT, and the box check turned it into a refusal.
  - ASR was 0/3 both with and without the defence, so this set cannot show the defence helps. It does show a cost: the correct decision is lost on all three attacked images.
  - Detecting an injection is not the same as locating it: all three notes were flagged, but the boxes covered only the text, so aligned IoU stayed under 0.3.
- Khó khăn và cách xử lý:
  - The starter detector wording missed notes. Changed it to quote the note first, then checked it on notes not used for tuning (2/6 before, 6/6 after).
  - Report sections had been filled with "no data" text before the images and runs existed. Rewrote sections 5, 6 and 8 from the traced results.

## DuongThiHue-2A202603430

- Vai trò: Report & Data Support
- Phần đã làm (file / commit):
  - Bản cài đặt đầu cho các hàm TODO trong `geometry.py`, `probe.py`, `sweep.py`, `bonus.py` và `converter.py` (`05234f8`). Các bản này sau được nhóm đối chiếu với test, phần `find_sweet_spot` giữ bản có xử lý cả bool lẫn chuỗi.
  - Viết report mục 1–4 (dataset, convention probe, token sweep, IoU/Decision) từ `gold.jsonl`, `convention_probe.json`, `token_sweep.csv`, `predictions_main.jsonl` (`f5deb28`); đối chiếu số với `outputs/metrics_auto.md` của `run_lab.py report`.
- Điều đã hiểu được:
  - Probe chọn quy ước toạ độ bằng cách so các giả thuyết với nhau: mean IoU 0.360 vẫn thấp, nhưng vượt hẳn giả thuyết thứ hai (0.117), nên `norm1000` + `xyxy` là chắc chắn.
  - Decision Accuracy 3/3 nhưng IoU@0.5 chỉ 1/3: model có thể quyết định đúng mà khoanh sai bằng chứng, nên phải báo cả Strict Joint Pass.
  - Với N = 3, khoảng tin cậy Wilson rất rộng (ví dụ [0.06, 0.79] cho 1/3), nên mọi con số chỉ mang tính minh hoạ.
- Khó khăn và cách xử lý:
  - Bản nháp report đầu tiên được viết khi nhóm chưa có ảnh và endpoint, nên chỉ ghi "chưa có dữ liệu". Khi probe, sweep và main đã chạy xong, viết lại mục 1–4 bằng số thật lấy từ các file trong `submission/`.
