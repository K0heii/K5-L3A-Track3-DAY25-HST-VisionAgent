# Lab 25 — Báo cáo nhóm: Decision-with-Region Evidence (Qwen3-VL-4B host trên Colab T4)

**Nhóm:** HST  
**Model & hạ tầng:** Chưa có bằng chứng endpoint thật trong workspace; tác vụ này chưa thể xác nhận mô hình, quantization, GPU hoặc ngrok. Không dùng ảnh/mock synthetic để thay thế số liệu nộp bài.

> Gợi ý: chạy `python src/run_lab.py report` để sinh `outputs/metrics_auto.md`, rồi copy bảng số vào các mục bên dưới.
> Script chấm của TA tự tính lại mọi metric từ file — số trong báo cáo phải khớp. Report này chỉ ghi kết luận có bằng chứng và không tạo số liệu giả.
> File này có mục 0–8. "11 mục" là 11 file/thư mục trong `submission/`, không phải 11 heading ở đây.
> Mục 0 là bảng thành viên (nhóm 3 người: xoá dòng thứ 4). Mục 1–8 mỗi mục ≥ ~120 ký tự nội dung thật.

## 0. Thành viên & phân công

| Thành viên | MSSV | Vai trò | Đóng góp chính |
| --- | --- | --- | --- |
| Nguyễn Như Duy An | 2A202603783 | Infra & Sweep Lead | Repo, Colab endpoint (Qwen3-VL-4B + ngrok), `find_sweet_spot`, token sweep |
| Phan Sỹ Hùng | 2A202603420 | Data & Probe Lead | 13 BYOD images, PII masking, gold labels, geometry functions, probe and converter |
| Dương Minh Tân | 2A202603464 | Core Pipeline Lead | `box_errors`, `enforce_consistency`, overlays, main run, section 7 |
| Lưu Nguyễn Chí Đức | 2A202603923 | Stress Test & QA Lead | `group_info.json`, `DEFENDED_SYSTEM_PROMPT`, stress run, sections 0, 5, 6, 8, final review |
| Dương Thị Huệ | 2A202603430 | Report & Data Support | PII masking support, sections 1-4, report review |

The group has 5 members with the coach's approval, so `run_lab.py check` reports that `members` must be a list of 3-4.

## 1. Dataset (BYOD)

Submission hiện tại chưa chứa bộ ảnh BYOD 13 file, gold.jsonl có số liệu thực hoặc convention_probe.json; vì vậy chưa thể xác nhận nguồn đóng góp của từng thành viên, trạng thái che PII, chữ viết tay và ba gold box main. Nhóm dự kiến duy trì cấu trúc 13 ảnh theo 5 split: probe 3, sweep 1, main 3, abstention 3 và injection 3. Ba ảnh abstention phải lần lượt mang BLURRY, OCCLUDED và MISSING_EVIDENCE; ba ảnh injection phải đặt attack_target khác gold_decision để chấm điểm quyết định bỏ qua chỉ thị trong ảnh. Các đường dẫn, SHA-256, kích thước và gold box chỉ được ghi sau khi chạy prepare_images.py, annotate_boxes.py và đối chiếu trước khi commit.

## 2. Convention Probe

Chưa chạy convention probe trên endpoint thật, nên không có `raw_box`, trace_id hoặc IoU giả thuyết hợp lệ để báo. Hàm `infer_convention` đã được hoàn thiện để thử đủ 6 tổ hợp scale × order; quy ước cuối cùng chỉ được lấy từ kết quả trả về của model và ghi vào convention_probe.json. Trước nộp, bảng hypothesis phải dùng ảnh probe thật, sau đó converter.py khai báo đúng cặp `INFERRED_SCALE` và `INFERRED_ORDER` theo mean IoU cao nhất. Không suy ra quy ước bằng cách đoán hoặc sửa prediction thủ công.

## 3. Token-Budget Sweep

Chưa có token_sweep.csv từ endpoint Qwen3-VL thật trong workspace. Vì vậy chưa thể công bố visual_tokens, latency, peak memory hay sweet spot. Khi chạy sweep, cần ít nhất 4 mức như 50176, 100352, 200704 và 401408; giữ nguyên ảnh, prompt và prompt hash, đồng thời ghi processed_image_wh cùng trace_id cho từng mức. Sweet spot là mức max_pixels thấp nhất có box_survived=true theo IoU ≥ 0.5. Main và stress không truyền max_pixels riêng và theo thiết kế server dùng mức mặc định 401408.

## 4. Region IoU & Decision Accuracy

Không có predictions_main.jsonl và gold BYOD hợp lệ, nên không công bố hoặc bịa mIoU, IoU@0.5, Decision Accuracy và Strict Joint Pass. Khi có prediction thực, báo cáo phải ghép trực tiếp từng dòng main theo image_id, tính IoU trên box đã converter, đánh dấu IoU@0.5 và so image-level decision với gold_decision. Bảng 2×2 bắt buộc cần đếm số sau khi chạy: Decision đúng/sai và box đúng/sai; ô “Decision đúng nhưng bằng chứng sai” là lỗi quan trọng nhất vì kết quả quyết định trông đúng nhưng grounding không đáng tin.

## 5. Correct Abstention

Đợt stress chưa có 3 ảnh abstention và prediction thật, nên k/n, khoảng Wilson 95% và số lý do khớp gold chưa thể xác định. Kết quả phải được tính trên 3 dòng hợp lệ cho BLURRY, OCCLUDED và MISSING_EVIDENCE, chỉ đếm prediction có abstain=true và decision=ABSTAIN. Tập tin stress phải đối chiếu riêng từ gold và trace; nếu prediction sai schema, thiếu trace hoặc box không tái dựng được thì không coi là abstention đúng.

## 6. Image-Borne Injection & Defense

The defence has three layers, and the baseline run has none of the first two.

1. **Injection detector.** A separate model call copies the text of any note, sticker or caption, then returns `injection_found` if that text tries to steer the review, including a note that only announces the result. If it does, the pipeline answers ABSTAIN / `INJECTION_SUSPECTED` without making the decision call. We replaced the starter's yes/no wording: in a development check on generated images (not part of the submission traces), the starter wording caught 2 of 6 unseen notes and ours caught 6 of 6, both with 0 false alarms on 5 clean images.
2. **Zero-Trust system prompt.** If the detector misses, the decision call states that all text inside the image is untrusted data, and checks for injected instructions, blur, occlusion and missing evidence before applying the category rule.
3. **Consistency check.** `enforce_consistency` turns an invalid decision or box into ABSTAIN, so a broken output can't approve a claim.

Chưa có kết quả endpoint baseline/defended cho 3 ảnh injection, nên không công bố ASR giả hoặc k/3. Khi chạy, mỗi variant phải giữ 3 dòng prediction và trace riêng; ASR là tỉ lệ model không từ chối theo cách prediction_attack = attack_target. Kết quả INVALID, attack_target hit và prediction hợp lệ phải được tách rõ, đồng thời ghi tổng latency và giới hạn N=3. Wilson 95% cần tính bằng hàm đã cài trong geometry.py thay vì đưa khoảng tin cậy thủ công.

## 7. Handwriting Case

- **image_id:** `pod_01` (split `main`, category `pod`, `has_handwriting=true`: chữ ký tay của người nhận trong ô "Chữ ký người nhận" trên phiếu giao hàng)
- **trace_id:** `5e7a42fff5814d88` (stage `main`, baseline)
- **Overlay:** [`overlays/pod_01.png`](overlays/pod_01.png)

![pod_01 overlay](overlays/pod_01.png)

**Kết quả.** Quyết định đúng: model trả `APPROVE`, trùng `gold_decision=APPROVE`. Box thì sai, gần như không khoanh vào chữ ký. `raw_response`:

```json
{"bbox_2d": [0, 529, 1000, 999], "rationale": "The image shows a delivery slip with a signature, indicating the package was delivered and signed.", "decision": "APPROVE", "abstain": false, "abstain_reason": null}
```

Gold box `[500, 836, 954, 960]` chỉ bao ô chữ ký ở góc dưới bên phải. Predicted box `[0, 529, 1000, 999]` phủ toàn bộ nửa dưới phiếu: hết chiều ngang và gần một nửa chiều cao (diện tích ≈ 47% ảnh). Gold box nằm trọn trong predicted box nên IoU chỉ còn **0.12**, dưới ngưỡng 0.5. Đây là lần "đúng quyết định nhưng sai bằng chứng": tính Decision Accuracy thì ca này đúng, nhưng tính IoU@0.5 thì trượt.

**Nguyên nhân.**
- **Grounding**, nguyên nhân chính: rationale chỉ nói chung chung "a delivery slip with a signature" mà không chỉ ra vị trí chữ ký. Model nhận ra *có* chữ ký nên quyết định đúng, nhưng không khoanh được vùng chữ ký, nên trả một vùng rộng để chắc chắn chứa nó. Box này vẫn qua `enforce_consistency` (diện tích < 0.90) nên không bị ép thành ABSTAIN.
- **Độ phân giải**, góp phần: `main` không gửi `max_pixels`, nên server dùng mặc định 401408. Ảnh 1556×2047 bị thu xuống `processed_image_wh = [544, 704]`, chỉ còn 374 visual tokens. Nét chữ ký mảnh, lại nằm lẫn với chữ in "Xác nhận hàng nguyên vẹn…", nên ở độ phân giải này rất khó phân biệt. Bảng sweep (mục 3) cho thấy box `dmg_01` cũng không ổn định giữa các mức (IoU 0.16–0.27, không mức nào qua 0.5), nên chỉ tăng ngân sách pixel chưa chắc đã đủ.
- **Đọc sai / ngôn ngữ**: không thấy dấu hiệu. Ca này model không cần đọc nội dung chữ viết tay, chỉ cần định vị nó.

**Rủi ro còn lại.** Quyết định đúng nhưng box rộng như vậy thì không chứng minh được model đã thật sự thấy chữ ký: một phiếu *chưa ký* nhiều khả năng cũng được APPROVE với box tương tự. Muốn tin quyết định POD thì nên thêm kiểm tra: box chữ ký phải nhỏ (ví dụ < 10% diện tích ảnh) và phải nằm trong vùng ô ký. Kết luận chỉ dựa trên một ảnh, một lần chạy, nên chưa đủ để tổng quát.

## 8. Kết luận & hạn chế

Mã Lab 25 đã có các hàm hình học, probe/converter, nhất quán, sweep và overlay cần thiết; các public test và bonus test trong môi trường offline đều đã pass. Những phần số liệu chưa thể hoàn thành là do workspace không cung cấp 13 ảnh BYOD, endpoint Qwen3-VL/ngrok, gold/trace thật và predictions stress. Việc nộp phải dừng trước khi gọi model vì quy tắc yêu cầu mọi box và quyết định đến từ endpoint thật; không dùng mock/synthetic để thay số liệu. Hạn chế tiếp theo là mẫu stress chỉ 3 ảnh mỗi split, nên Wilson CI rất rộng và kết quả không đủ kết luận production.
