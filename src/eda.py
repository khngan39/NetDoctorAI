import pandas as pd

# Đọc file CSV thực tế trong thư mục data/raw
df = pd.read_csv("data/raw/localnet_dynamics.csv")

# Sắp xếp theo thời gian (kiểm tra nếu có cột epoch_s)
if "epoch_s" in df.columns:
    df = df.sort_values("epoch_s")

print("--- KÍCH THƯỚC DỮ LIỆU ---")
print(df.shape)

print("\n--- KIỂU DỮ LIỆU CÁC CỘT ---")
print(df.dtypes)

print("\n--- TỶ LỆ GIÁ TRỊ THIẾU (TOP 15) ---")
print(df.isna().mean().sort_values(ascending=False).head(15))

print("\n--- TỶ LỆ CÁC CỘT NHÃN ---")
print(df.filter(like="label_").mean())

if "date_local" in df.columns and {"label_anomaly", "label_gateway_degraded"}.issubset(df.columns):
    print("\n--- TỶ LỆ BẤT THƯỜNG THEO NGÀY ---")
    print(df.groupby("date_local")[["label_anomaly", "label_gateway_degraded"]].mean())