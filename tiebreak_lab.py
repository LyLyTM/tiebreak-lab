"""Kiểm toán định lượng abstract arXiv:2612.45779.

Chỉ dùng số in trong abstract chính thức + đồ chơi tự dựng (mô phỏng
xếp hạng positional vs midrank trên mục nhị phân độc lập, hạt giống cố
định). Không chạy mã/dữ liệu gốc. Số hữu tỉ chính xác bằng Fraction,
thư viện chuẩn thuần.
"""
import math
import random
from fractions import Fraction

# --- Số trong abstract ---
NOMINAL_LEVEL = Fraction(1, 100)          # mức danh nghĩa 1%
MAX_NULL_REJECT = Fraction(100, 100)      # bác bỏ tới 100% mẫu null
ROWS_PA = 200                             # parallel analysis ở 200 hàng
PA_POSITIONAL_MAX = Fraction(13, 1000)    # chọn đúng tối đa 1,3%
PA_MIDRANK_LO = Fraction(785, 1000)       # midrank 78,5%
PA_MIDRANK_HI = Fraction(100, 100)        # ... tới 100%


def false_alarm_inflation():
    """Tỉ lệ bác bỏ tối đa / mức danh nghĩa, và phần vượt (điểm %)."""
    return MAX_NULL_REJECT / NOMINAL_LEVEL, (MAX_NULL_REJECT - NOMINAL_LEVEL) * 100


def pa_gap():
    """Khoảng cách điểm % tối thiểu và tỉ lệ đúng midrank/positional."""
    gap_pp = (PA_MIDRANK_LO - PA_POSITIONAL_MAX) * 100
    ratio_lo = PA_MIDRANK_LO / PA_POSITIONAL_MAX
    ratio_hi = PA_MIDRANK_HI / PA_POSITIONAL_MAX
    return gap_pp, ratio_lo, ratio_hi


def pa_error_rates():
    """Tỉ lệ chọn SAI số thành phần: positional tối thiểu, midrank tối đa."""
    return (1 - PA_POSITIONAL_MAX) * 100, (1 - PA_MIDRANK_LO) * 100


def smallest_denominator(pct_tenths):
    """Mẫu số nguyên nhỏ nhất cho tỉ lệ làm tròn 1 chữ số thập phân %.

    pct_tenths: giá trị x10, ví dụ 13 nghĩa 1,3%. Trả (k, n) nhỏ nhất
    sao cho round(1000*k/n) == pct_tenths (làm tròn nửa lên).
    """
    for n in range(1, 100000):
        for k in range(0, n + 1):
            v = Fraction(1000 * k, n)
            rounded = math.floor(v + Fraction(1, 2))
            if rounded == pct_tenths:
                return k, n
    raise ValueError("không tìm thấy")


def up_to_mean_toy(n_configs=10, worst=Fraction(1), rest=Fraction(1, 100)):
    """'Up to 100%' tương thích trung bình thấp nếu nhiều cấu hình khác."""
    return (worst + (n_configs - 1) * rest) / n_configs


# --- Đồ chơi xếp hạng thật ---
def positional_ranks(col):
    """Hạng phân biệt 1..n, hòa phá theo vị trí hàng (double sorting)."""
    order = sorted(range(len(col)), key=lambda i: (col[i], i))
    ranks = [0.0] * len(col)
    for r, i in enumerate(order, start=1):
        ranks[i] = float(r)
    return ranks


def midranks(col):
    """Hạng trung bình trong nhóm hòa."""
    order = sorted(range(len(col)), key=lambda i: col[i])
    ranks = [0.0] * len(col)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and col[order[j + 1]] == col[order[i]]:
            j += 1
        avg = (i + 1 + j + 1) / 2.0
        for t in range(i, j + 1):
            ranks[order[t]] = avg
        i = j + 1
    return ranks


def correlation_matrix(cols):
    p = len(cols)
    n = len(cols[0])
    means = [sum(c) / n for c in cols]
    sds = [math.sqrt(sum((x - means[j]) ** 2 for x in cols[j])) for j in range(p)]
    return [[sum((cols[a][i] - means[a]) * (cols[b][i] - means[b])
                 for i in range(n)) / (sds[a] * sds[b])
             for b in range(p)] for a in range(p)]


def largest_eigenvalue(mat, iters=500):
    """Power iteration xác định cho ma trận đối xứng."""
    p = len(mat)
    v = [1.0 / math.sqrt(p)] * p
    for _ in range(iters):
        w = [sum(mat[a][b] * v[b] for b in range(p)) for a in range(p)]
        norm = math.sqrt(sum(x * x for x in w))
        v = [x / norm for x in w]
    return sum(v[a] * sum(mat[a][b] * v[b] for b in range(p)) for a in range(p))


def null_toy(n=200, p=10, q=0.5, seed=20261230):
    """Mục nhị phân ĐỘC LẬP: eigenvalue lớn nhất positional vs midrank."""
    rng = random.Random(seed)
    data = [[1 if rng.random() < q else 0 for _ in range(n)] for _ in range(p)]
    pos = [positional_ranks(c) for c in data]
    mid = [midranks(c) for c in data]
    return (largest_eigenvalue(correlation_matrix(pos)),
            largest_eigenvalue(correlation_matrix(mid)))


def reversal_toy(n=200, p=10, q=0.5, seed=20261230):
    """Đảo mã một nửa mục (0<->1): eigenvalue midrank giữ, positional đổi."""
    rng = random.Random(seed)
    data = [[1 if rng.random() < q else 0 for _ in range(n)] for _ in range(p)]
    flipped = [[1 - x for x in c] if j % 2 == 0 else list(c)
               for j, c in enumerate(data)]
    out = {}
    for name, ranker in (("positional", positional_ranks), ("midrank", midranks)):
        before = largest_eigenvalue(correlation_matrix([ranker(c) for c in data]))
        after = largest_eigenvalue(correlation_matrix([ranker(c) for c in flipped]))
        out[name] = (before, after)
    return out


def displacement_variance(tie_size):
    """Phương sai độ lệch vị trí trong nhóm hòa kích thước m (đều 0..m-1)."""
    m = tie_size
    return Fraction(m * m - 1, 12)
