# tiebreak-lab

Kiểm toán định lượng abstract arXiv:2612.45779 — *Position-Based
Tie-Breaking Distorts Rank-Based Component Selection Even After
Recalibration* (Albert Nasybullin, Artem Tuzov, Safina Mukhamedshina,
Artem Mikhailin, Dmitrii Vizitei, nộp 29/12/2026). Chỉ đọc abstract
chính thức, không chạy mã/dữ liệu gốc; số hữu tỉ chính xác bằng
`Fraction` cộng đồ chơi mô phỏng tự dựng (hạt giống cố định), thư
viện chuẩn thuần.

## Khẳng định gốc trong abstract

Double sorting gán hạng phân biệt cho quan sát hòa nhau; vì các đặc
trưng dùng chung vị trí hàng, độ lệch tạo thành phần vị trí trong
rank-correlation PCA. Bài suy ra phân rã chính xác của méo này và
kiểm tra hệ quả lên kiểm định eigenvalue và parallel analysis. Trên
mục nhị phân độc lập, kiểm định mức danh nghĩa **1%** bác bỏ **tới
100%** mẫu null. Hiệu chuẩn lại từng cách xếp hạng trên null của nó
khôi phục kiểm soát báo động giả nhưng không khôi phục thu hồi nhân
tố: nhân tố nhị phân trái dấu ở **200 hàng**, parallel analysis chọn
đúng số thành phần tối đa **1,3%** mẫu, so với **78,5–100%** bằng
hạng trung bình (midrank). Trong questionnaire công khai, đảo mã một
số mục giữ nguyên eigenvalue midrank nhưng đổi kết quả hạng vị trí.
Abstract không in số cấu hình/mẫu mô phỏng, eigenvalue, số mục hay
mức thay đổi trong questionnaire, hay tỉ lệ hòa.

## Phát hiện

- **Bác bỏ null gấp 100 lần mức danh nghĩa:** tới 100% ở mức 1% là
  vượt **99 điểm %**. Nhưng "up to" là cực đại trên số cấu hình
  không in — đồ chơi 10 cấu hình (1 cái 100%, 9 cái đúng 1%) cho
  trung bình 10,9% vẫn khớp nguyên văn.
- **Parallel analysis gần như luôn sai:** positional chọn đúng tối đa
  1,3% nghĩa chọn **sai ít nhất 98,7%**; midrank sai tối đa 21,5%.
  Chênh tối thiểu **77,2 điểm %**, midrank đúng gấp **60,38–76,92
  lần** ở cận positional.
- **Độ hạt phần trăm không lộ mẫu số:** 1,3% khớp phân số nhỏ nhất
  1/75, 78,5% khớp 51/65 — số mẫu mô phỏng thật không in nên sai
  số Monte Carlo của cả hai đầu không đọc được từ abstract.
- **Đồ chơi null tự dựng tái hiện cơ chế:** 200 hàng × 10 mục nhị
  phân độc lập thật, eigenvalue lớn nhất của ma trận tương quan hạng
  là **3,190** (positional) so với **1,303** (midrank) — thành phần
  vị trí tự sinh dù không có cấu trúc thật.
- **Đồ chơi đảo mã khớp kiểm tra bất biến:** đảo mã nửa số mục,
  eigenvalue lớn nhất midrank giữ nguyên tới 6 chữ số thập phân
  (1,303324 → 1,303324), positional đổi 3,189914 → 2,943604 (chênh
  0,246). Abstract không in mức đổi tương ứng trên questionnaire.
- **Độ lệch trong nhóm hòa lớn theo cỡ nhóm:** phương sai độ lệch
  vị trí (m²−1)/12; nhóm hòa 100 (điển hình mục nhị phân 200 hàng)
  SD ≈ 28,87 hạng, trong khi midrank độ lệch 0 theo định nghĩa.
- **Hiệu chuẩn ≠ thu hồi:** abstract tách rõ hai tính chất — hiệu
  chuẩn lại sửa báo động giả nhưng chọn đúng vẫn ≤1,3%. Đây là điểm
  mạnh trình bày: không để "đã hiệu chuẩn" che mất hỏng cấu trúc.

## Chạy

```bash
python3 benchmark.py          # 6 bảng kiểm toán
python3 -m unittest -v        # 11 test
```

## English summary

Quantitative audit of the arXiv:2612.45779 abstract using exact
`Fraction` arithmetic plus a seeded toy simulation, standard library
only. Rejecting up to 100% of null samples at nominal 1% is a 100x
inflation (+99 points), though "up to" hides the configuration count
(a 10-configuration toy averaging 10.9% still matches). Parallel
analysis at 200 rows picks the true count at most 1.3% of the time
with positional ranks — wrong at least 98.7% — versus 78.5–100%
correct with midranks, a gap of at least 77.2 points (60.38–76.92x).
A toy of 200x10 truly independent binary items reproduces the
mechanism: largest rank-correlation eigenvalue 3.190 positional vs
1.303 midrank, and reversing half the item codings leaves the
midrank eigenvalue unchanged to 6 decimals while the positional one
moves by 0.246.
