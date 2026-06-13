import pandas as pd

def clean_and_export_car_data():
    print("⏳ Downloading and cleaning Kaggle car data...")
    
    # رابط بيانات السيارات
    car_url = "https://raw.githubusercontent.com/selva86/datasets/master/Cars93.csv"
    df = pd.read_csv(car_url)
    
    # 1. تنظيف سريع (اختيار الأعمدة المهمة لينا بس عشان الملف يبقى خفيف ونظيف)
    important_columns = ['Manufacturer', 'Model', 'Type', 'Min.Price', 'Price', 'Max.Price', 'Horsepower', 'MPG.city', 'Weight']
    df_clean = df[important_columns]
    
    # 2. مسح أي سطور فيها خانات فاضية في الأعمدة دي
    df_clean = df_clean.dropna()
    
    print("✅ Data is cleaned and filtered!")
    print("-" * 50)
    
    # 3. السحر كله هنا: تصدير البيانات لملف Excel حقيقي على جهازك
    output_filename = "cleaned_car_data.xlsx"
    df_clean.to_excel(output_filename, index=False)
    
    print(f"🎉 Success! A beautiful Excel file named '{output_filename}' has been created in your folder.")
    print("You can now open this file directly in Power BI or Excel!")

if __name__ == "__main__":
    clean_and_export_car_data()