import pandas as pd

def load_data():
    while True:
        file_name = input("Enter file name:")
        try:
            df = pd.read_csv(file_name,encoding="latin1")
            print("\n Data loaded sucessfully!")
            return df
        except FileNotFoundError:
            print("\n file not fount. please try again.")
        except Exception as e:
            print("\n Error:",e)

def preview_data(df):
    print("\n========= DATA preview=======")
    print(f"\nTotal rows:{df.shape[0]}")
    print(f"\nTotal columns:{df.shape[1]}")
    print(f"\ncolumn name:{df.columns}\n")
    print(f"\nTop 5 Rows:{df.head()}")

def numeric_value(df):
    print("\n======Numeric Data Analysis=====")
    numeric_columns= df.select_dtypes(include = "number").columns

    if len(numeric_columns)==0:
        print("No numeric column found!")
        return
    print("numeric columns")
    column = input("Enter column name:")
    if column not in numeric_columns:
        print("Invalid numeric column!")
        return 
    while True:
        print("\n===CHOOSE OPERATION===")

        print("Enter 1 for sum.")
        print("Enter 2 for Mean.")
        print("Enter 3 for minimum value.")
        print("Enter 4 for maximum value.")
        print("Enter 5 for count.")  

        operation = input("Enter op choice:")

        if operation =="1":
            print(f"\nTotal Sum of {column}:",df[column].sum())
        elif operation =="2":
            print(f"\nAverage of {column}:",df[column].mean()) 
        elif operation =="3":
            print(f"\nMinimum value of{column}:",df[column].min())
        elif operation =="4":
            print(f"\nMaximum value of{column}:",df[column].max()) 
        elif operation =="5":
            print(f"\ncoumnt of available values in{column}:",df[column].count())        
        else:
            print("INVALID OPERATION CHOICE.")
            break

def check_missing(df):
    print("\n column:")
    column = input("Enter column name:")
    if column in df.columns:
        missing_value = df[column].isnull().sum()
        if missing_value >0:
            print(f"\n missing value in '{column}' ={missing_value}")
        else:
            print(f"No missing value found in {column}")
    else:
        print("Column not found")

def text_histogram(df):
    print("Numeric Columns:")
    numeric_columns= df.select_dtypes(include = "number").columns
    print(numeric_columns)

    column = input("Enter Numeric Column Name:")
    
    if column not in numeric_columns:
        print("Invalid Column Name.")
        return
    
    data = df[column]
    print("\nValue Range\t\tCount")
    print("0-100\t\t",((data >=0)&(data<=100)).sum())
    print("101-200\t\t",((data>=101)&(data<=200)).sum())
    print("201-300\t\t",((data>=201)&(data<=300)).sum())
    print("301+\t\t",(data>=301).sum())

def main():
    print("="*10,"DATA ANALYTICS TOOL","="*10)

    df=load_data()
    while True:
        print("\n======MENU=======\n")
        print("Press 1 to preview data.")
        print("Press 2 to Analyze Numeric column.")            
        print("Press 3 to check missing values.")
        print("Press 4 for text Histogram")
        print("Press 5 to EXIT.")

        choice = input("Enter your choice:")
            
        if choice =="1":
            preview_data(df)
            
        elif choice =="2":
            numeric_value(df)

        elif choice =="3":
            check_missing(df)

        elif choice =="4":
            text_histogram(df)
            
        elif choice =="5":
            print("\nTHANK YOU! FOR USING THE DATA ANALYTICS TOOL.")
            break
        else:
            print("Invalid Choice.")

if __name__=="__main__":
    main()
