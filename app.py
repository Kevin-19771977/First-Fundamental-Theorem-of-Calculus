
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt

# =========================
# Streamlit 基本設定
# =========================
st.set_page_config(
    page_title="微積分第一基本定理視覺化工具",
    page_icon="📘",
    layout="wide",
)

plt.rcParams["font.size"] = 11


# =========================
# 自訂樣式
# =========================
st.markdown(
    """
    <style>
    .main-title {
        font-size: 2rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
    }
    .sub-text {
        color: #555555;
        margin-bottom: 1rem;
    }
    .formula-box {
        background-color: #f7f9fc;
        border: 1px solid #e6ebf2;
        border-radius: 16px;
        padding: 1rem 1.2rem;
        margin-bottom: 0.8rem;
    }
    .soft-card {
        background-color: #ffffff;
        border: 1px solid #edf1f7;
        border-radius: 18px;
        padding: 1rem 1.1rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.03);
        margin-bottom: 0.8rem;
    }
    .small-note {
        color: #666666;
        font-size: 0.95rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# =========================
# 安全函數解析
# =========================
ALLOWED_NAMES = {
    "np": np,
    "sin": np.sin,
    "cos": np.cos,
    "tan": np.tan,
    "exp": np.exp,
    "log": np.log,
    "sqrt": np.sqrt,
    "abs": np.abs,
    "pi": np.pi,
    "e": np.e,
}


def parse_function(expr: str):
    """將字串函數轉成可作用於 numpy array 的函數。"""
    expr = expr.strip()

    def f(x):
        local_dict = {"x": x}
        return eval(expr, {"__builtins__": {}}, {**ALLOWED_NAMES, **local_dict})

    # 預先測試
    test_x = np.array([0.0, 1.0], dtype=float)
    test_y = f(test_x)
    _ = np.asarray(test_y, dtype=float)
    return f


def safe_eval_function(f, x):
    y = f(x)
    return np.asarray(y, dtype=float)


def cumulative_integral(x_grid: np.ndarray, y_grid: np.ndarray) -> np.ndarray:
    """使用梯形法計算從 x_grid[0] 到各點的累積積分。"""
    A = np.zeros_like(x_grid, dtype=float)
    dx = np.diff(x_grid)
    avg_h = 0.5 * (y_grid[:-1] + y_grid[1:])
    A[1:] = np.cumsum(dx * avg_h)
    return A


# =========================
# Session State
# =========================
if "func_expr" not in st.session_state:
    st.session_state.func_expr = "x**2"

if "a_val" not in st.session_state:
    st.session_state.a_val = 0.0

if "b_val" not in st.session_state:
    st.session_state.b_val = 4.0

if "current_x" not in st.session_state:
    st.session_state.current_x = 2.0

if "delta_x" not in st.session_state:
    st.session_state.delta_x = 0.2

if "n_points" not in st.session_state:
    st.session_state.n_points = 800


PRESET_FUNCS = {
    "f(x)=x": "x",
    "f(x)=x²": "x**2",
    "f(x)=sin(x)": "sin(x)",
    "f(x)=cos(x)": "cos(x)",
    "f(x)=e^x": "exp(x)",
    "f(x)=e^{-x²}": "exp(-x**2)",
}


# =========================
# 標題區
# =========================
st.markdown('<div class="main-title">微積分第一基本定理視覺化工具</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-text">以累積函數視角觀察 '
    r'$A(x)=\int_a^x f(t)\,dt$ 與 $A^\prime(x)=f(x)$ 的動態關係。</div>',
    unsafe_allow_html=True,
)

formula_col1, formula_col2 = st.columns([1, 1])

with formula_col1:
    st.markdown('<div class="formula-box">', unsafe_allow_html=True)
    st.latex(r"A(x)=\int_a^x f(t)\,dt")
    st.markdown(
        '<div class="small-note">A(x) 表示從固定起點 a 到目前位置 x 的累積量。</div>',
        unsafe_allow_html=True,
    )
    st.markdown('</div>', unsafe_allow_html=True)

with formula_col2:
    st.markdown('<div class="formula-box">', unsafe_allow_html=True)
    st.latex(r"A^\prime(x)=f(x)")
    st.markdown(
        '<div class="small-note">第一基本定理指出：累積函數的瞬時變化率，等於原函數當下的值。</div>',
        unsafe_allow_html=True,
    )
    st.markdown('</div>', unsafe_allow_html=True)


# =========================
# 預設函數按鈕
# =========================
st.markdown("### 預設函數快速切換")

button_cols = st.columns(len(PRESET_FUNCS))
for i, (label, expr) in enumerate(PRESET_FUNCS.items()):
    with button_cols[i]:
        if st.button(label, use_container_width=True):
            st.session_state.func_expr = expr

st.markdown("---")


# =========================
# 左右版面
# =========================
left_col, right_col = st.columns([1.1, 2.2])

with left_col:
    st.markdown("### 參數設定")

    func_expr = st.text_input(
        "輸入函數 f(x)",
        value=st.session_state.func_expr,
        help="可輸入：x、x**2、sin(x)、np.sin(x)、exp(-x**2)、log(x+1)",
    )
    st.session_state.func_expr = func_expr

    a_val = st.number_input("起點 a", value=float(st.session_state.a_val), step=0.1, format="%.2f")
    b_val = st.number_input("終點 b", value=float(st.session_state.b_val), step=0.1, format="%.2f")
    n_points = st.slider("取樣點數 n", min_value=200, max_value=2000, value=int(st.session_state.n_points), step=100)

    st.session_state.a_val = a_val
    st.session_state.b_val = b_val
    st.session_state.n_points = n_points

    if b_val <= a_val:
        st.error("終點 b 必須大於起點 a。")
        st.stop()

    # 目前 x 與 Δx
    if st.session_state.current_x < a_val:
        st.session_state.current_x = a_val
    if st.session_state.current_x > b_val:
        st.session_state.current_x = b_val

    x_step = max((b_val - a_val) / 200, 0.01)

    current_x = st.slider(
        "目前 x",
        min_value=float(a_val),
        max_value=float(b_val),
        value=float(st.session_state.current_x),
        step=float(x_step),
    )
    st.session_state.current_x = current_x

    delta_x = st.slider(
        "Δx（差商）",
        min_value=0.01,
        max_value=min(1.0, max(0.05, b_val - a_val)),
        value=float(min(st.session_state.delta_x, min(1.0, max(0.05, b_val - a_val)))),
        step=0.01,
    )
    st.session_state.delta_x = delta_x

    st.markdown("### 可直接測試的函數")
    st.code(
        "x\n"
        "x**2\n"
        "sin(x)\n"
        "cos(x)\n"
        "exp(x)\n"
        "exp(-x**2)\n"
        "log(x+1)",
        language="python",
    )

    st.markdown("### 研究觀察提示")
    st.markdown(
        "- 當 **x** 往右移動時，觀察面積如何累積成 **A(x)**。\n"
        "- 當 **Δx** 變小時，觀察差商是否更接近 **f(x)**。\n"
        "- 比較原函數圖與累積函數圖之間的變化關係。"
    )

# =========================
# 函數建立與計算
# =========================
try:
    f = parse_function(func_expr)
except Exception as e:
    st.error(f"函數解析失敗：{e}")
    st.stop()

x_grid = np.linspace(a_val, b_val, n_points)

try:
    y_grid = safe_eval_function(f, x_grid)
except Exception as e:
    st.error(f"函數計算失敗：{e}")
    st.stop()

if np.any(~np.isfinite(y_grid)):
    st.error("函數值中出現非有限數（例如 NaN 或 inf），請修改函數或區間。")
    st.stop()

A_grid = cumulative_integral(x_grid, y_grid)

y0 = float(safe_eval_function(f, np.array([current_x]))[0])
A0 = float(np.interp(current_x, x_grid, A_grid))

x1 = min(current_x + delta_x, b_val)
if np.isclose(x1, current_x):
    x1 = max(current_x - delta_x, a_val)

A1 = float(np.interp(x1, x_grid, A_grid))
dq = (A1 - A0) / (x1 - current_x) if not np.isclose(x1, current_x) else np.nan
error = abs(dq - y0) if np.isfinite(dq) else np.nan


# =========================
# 右側：數值與圖形
# =========================
with right_col:
    metric_cols = st.columns(4)
    metric_cols[0].metric("f(x₀)", f"{y0:.8f}")
    metric_cols[1].metric("A(x₀)", f"{A0:.8f}")
    metric_cols[2].metric("差商", f"{dq:.8f}")
    metric_cols[3].metric("|差商 - f(x₀)|", f"{error:.8f}")

    fig, axes = plt.subplots(2, 2, figsize=(14, 9))
    fig.subplots_adjust(hspace=0.35, wspace=0.25)

    ax1 = axes[0, 0]
    ax2 = axes[0, 1]
    ax3 = axes[1, 0]
    ax4 = axes[1, 1]

    # 圖1：原函數與陰影面積
    ax1.plot(x_grid, y_grid, linewidth=2, label="f(x)")
    x_fill = x_grid[x_grid <= current_x]
    y_fill = y_grid[x_grid <= current_x]
    if len(x_fill) >= 2:
        ax1.fill_between(x_fill, 0, y_fill, alpha=0.35, label=r"$\int_a^x f(t)\,dt$")
    ax1.axvline(a_val, linestyle="--", linewidth=1)
    ax1.axvline(current_x, linestyle="--", linewidth=1)
    ax1.scatter([current_x], [y0], s=40)
    ax1.set_title("原函數 f(x) 與從 a 到 x 的累積面積")
    ax1.set_xlabel("x")
    ax1.set_ylabel("y")
    ax1.grid(True, alpha=0.3)
    ax1.legend()

    # 圖2：累積函數 A(x)
    ax2.plot(x_grid, A_grid, linewidth=2, label=r"$A(x)=\int_a^x f(t)\,dt$")
    ax2.scatter([current_x], [A0], s=40)
    ax2.axvline(current_x, linestyle="--", linewidth=1)
    ax2.set_title("累積函數 A(x)")
    ax2.set_xlabel("x")
    ax2.set_ylabel("A(x)")
    ax2.grid(True, alpha=0.3)
    ax2.legend()

    # 圖3：f(x) 與差商比較
    local_points = np.linspace(a_val, b_val - delta_x, max(100, n_points // 8))
    dq_x = []
    dq_y = []

    for xx in local_points:
        xx2 = xx + delta_x
        if xx2 <= b_val:
            AA0 = float(np.interp(xx, x_grid, A_grid))
            AA1 = float(np.interp(xx2, x_grid, A_grid))
            dq_x.append(xx)
            dq_y.append((AA1 - AA0) / (xx2 - xx))

    dq_x = np.array(dq_x)
    dq_y = np.array(dq_y)

    ax3.plot(x_grid, y_grid, linewidth=2, label="f(x)")
    if len(dq_x) > 0:
        ax3.plot(dq_x, dq_y, linestyle="--", linewidth=1.8, label="difference quotient of A(x)")
    ax3.scatter([current_x], [y0], s=40, label="f(x₀)")
    if np.isfinite(dq):
        ax3.scatter([current_x], [dq], s=40, label="dq at x₀")
    ax3.set_title("f(x) 與 A(x) 差商近似比較")
    ax3.set_xlabel("x")
    ax3.set_ylabel("value")
    ax3.grid(True, alpha=0.3)
    ax3.legend()

    # 圖4：A(x) 局部差商示意
    ax4.plot(x_grid, A_grid, linewidth=2, label="A(x)")
    ax4.scatter([current_x, x1], [A0, A1], s=40)
    if not np.isclose(x1, current_x):
        slope = dq
        line_x = np.array([max(a_val, current_x - 0.5), min(b_val, current_x + 0.5)])
        line_y = A0 + slope * (line_x - current_x)
        ax4.plot(line_x, line_y, linestyle="--", linewidth=2, label="secant approximation")
    ax4.axvline(current_x, linestyle="--", linewidth=1)
    ax4.axvline(x1, linestyle="--", linewidth=1)
    ax4.set_title("A(x) 的局部差商示意")
    ax4.set_xlabel("x")
    ax4.set_ylabel("A(x)")
    ax4.grid(True, alpha=0.3)
    ax4.legend()

    st.pyplot(fig, use_container_width=True)

st.markdown("### 概念解讀")
st.markdown(
    '<div class="soft-card">', unsafe_allow_html=True
)
st.latex(r"\frac{A(x+\Delta x)-A(x)}{\Delta x}\approx f(x)")
st.markdown(
    fr"""
當目前位置取在 **x = {current_x:.4f}** 時：

- 原函數值為 **f(x₀) = {y0:.8f}**
- 累積函數值為 **A(x₀) = {A0:.8f}**
- 差商近似為 **{dq:.8f}**
- 誤差 **|差商 - f(x₀)| = {error:.8f}**

當 **Δx** 越小時，通常可以更清楚觀察到：

\[
\frac{{A(x+\Delta x)-A(x)}}{{\Delta x}} \to f(x)
\]

這就是微積分第一基本定理在數值與圖形上的核心意義。
"""
)
st.markdown('</div>', unsafe_allow_html=True)
