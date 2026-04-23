# 微積分第一基本定理 Streamlit 網頁版

這是一套可直接部署到 **Streamlit Community Cloud** 或一般雲端主機的教學工具，主題是：

**微積分第一基本定理（First Fundamental Theorem of Calculus）**

核心功能包含：
- 原函數 `f(x)` 圖形
- 從固定起點 `a` 到目前位置 `x` 的累積面積
- 累積函數 `A(x)=∫_a^x f(t)dt`
- 差商 `[A(x+Δx)-A(x)] / Δx`
- 與 `f(x)` 的即時比較
- 中文介面
- 預設函數按鈕切換
- 美化後的數學式顯示

---

## 檔案結構

```text
FTC_Streamlit_Upload_Package/
│
├─ app.py
├─ requirements.txt
├─ README.md
└─ .streamlit/
   └─ config.toml
```

---

## 本機執行方式

### 1. 安裝套件
```bash
pip install -r requirements.txt
```

### 2. 啟動
```bash
streamlit run app.py
```

---

## 可直接測試的函數

```python
x
x**2
sin(x)
cos(x)
exp(x)
exp(-x**2)
log(x+1)
```

---

## 上傳到 Streamlit Community Cloud

1. 把整個資料夾上傳到 GitHub
2. 登入 Streamlit Community Cloud
3. 選擇你的 GitHub repository
4. Main file path 填入：
   `app.py`
5. 按 Deploy

---

## 教學使用建議

這套工具適合拿來展示：

- 定積分作為累積量
- 變上限積分函數的意義
- 為什麼 `A'(x)=f(x)`
- 差商如何逼近原函數值

---

## 後續可以再升級的方向

- 學生作答區
- 前測／後測頁面
- 問卷頁面
- CSV 紀錄存檔
- 教師查看結果頁
- 更多預設函數
- 自訂教學任務單
