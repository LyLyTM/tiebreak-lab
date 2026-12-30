"""In 6 bảng kiểm toán từ số trong abstract arXiv:2612.45779."""
from fractions import Fraction

import tiebreak_lab as lab

print("== Bảng 1: census con số trong abstract ==")
print("1 mức danh nghĩa (1%), 1 cận bác bỏ null (tới 100%), 1 cỡ mẫu "
      "(200 hàng), 3 số parallel analysis (<=1,3% vs 78,5-100%); "
      "0 số cấu hình/mẫu mô phỏng, 0 eigenvalue, 0 số questionnaire")

print("\n== Bảng 2: bác bỏ null ở mức danh nghĩa 1% ==")
infl, excess = lab.false_alarm_inflation()
print(f"tới 100% = {float(infl):.0f}x mức danh nghĩa, vượt "
      f"{float(excess):.0f} điểm %; 'up to' là cực đại trên số cấu hình "
      "không in")
print(f"đồ chơi 10 cấu hình (1 cái 100%, 9 cái đúng 1%): trung bình "
      f"{float(lab.up_to_mean_toy())*100:.1f}% vẫn khớp 'up to 100%'")

print("\n== Bảng 3: parallel analysis 200 hàng, chọn đúng số thành phần ==")
gap, rlo, rhi = lab.pa_gap()
print(f"positional <=1,3% vs midrank 78,5-100%: chênh tối thiểu "
      f"{float(gap):.1f} điểm %, midrank đúng gấp {float(rlo):.2f}-"
      f"{float(rhi):.2f}x (ở cận positional)")
perr, merr = lab.pa_error_rates()
print(f"chọn SAI: positional >={float(perr):.1f}%, midrank "
      f"<={float(merr):.1f}%")

print("\n== Bảng 4: độ hạt phần trăm in (mẫu số nguyên nhỏ nhất khớp làm tròn) ==")
for label, tenths in (("1,3%", 13), ("78,5%", 785)):
    k, n = lab.smallest_denominator(tenths)
    print(f"{label}: {k}/{n} = {100*k/n:.4f}% là phân số nhỏ nhất làm tròn "
          f"ra {label}; số mẫu mô phỏng thật không in")

print("\n== Bảng 5: đồ chơi null thật (200 hàng x 10 mục nhị phân độc lập, seed cố định) ==")
pos, mid = lab.null_toy()
print(f"eigenvalue lớn nhất ma trận tương quan hạng: positional {pos:.3f} "
      f"vs midrank {mid:.3f} (độc lập thật: kỳ vọng ~1 + nhiễu lấy mẫu)")
rev = lab.reversal_toy()
for name in ("positional", "midrank"):
    b, a = rev[name]
    print(f"đảo mã nửa số mục, {name}: eigenvalue lớn nhất {b:.6f} -> "
          f"{a:.6f} (chênh {abs(a-b):.6f})")

print("\n== Bảng 6: độ lệch trong nhóm hòa ==")
for m in (2, 10, 50, 100):
    var = lab.displacement_variance(m)
    print(f"nhóm hòa {m}: phương sai độ lệch vị trí {float(var):.2f} "
          f"(SD {(float(var))**0.5:.2f} hạng); midrank độ lệch 0 theo định nghĩa")
print("hiệu chuẩn lại khôi phục kiểm soát báo động giả nhưng không khôi "
      "phục chọn đúng: hai tính chất khác nhau, abstract tách rõ")
