import numpy as np 
import pandas as pd
Data = {
"City":["Paris", "London", "Damascus"],
"Flight_Cost":[800.0, 1000.0, 300.0],
"Days":[3.0, 4.0, 30.0],
"Hotel_Per_Night":[100.0, 150.0, 50.0]
}
df = pd.DataFrame(Data)
while True:
    Budget = float(input("أدخل الميزانية: "))
    print("تاكاليف الإقامة: \n")
    sss = np.multiply(df['Hotel_Per_Night'], df['Days'])
    print("أجمالي تكاليف الإقامة: ", sss.sum())
    print(sss)
    ccc = np.array(df['Flight_Cost']).sum()
    zzz = sss.sum() + ccc
    print("أجمالي كافة التكاليف: ", zzz)
    if Budget >= zzz:
        print("الميزانية كافية يمكننك الذهاب")
        
    else:
        print("ميزانية غير كافية أجمع المزيد من المال")
      
