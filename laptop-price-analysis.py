import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

filepath="https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-Coursera/laptop_pricing_dataset_mod2.csv"

df = pd.read_csv(filepath)

# print(df.head())

def print_reg_plots(x,y,df):

    sns.regplot(x=x , y=y , data = df)
    plt.ylim(0,)
    plt.show()

def print_box_plots(x,y,df):

    sns.boxplot(x=x , y=y , data = df)
    plt.show()

def print_correlation(x , y , df):
    return df[[x,y]].corr()

#print_reg_plots('CPU_frequency' , 'Price' , df)
#print_reg_plots('Screen_Size_inch' , 'Price' , df)
#print_reg_plots('Weight_pounds' , 'Price' , df)
#print_box_plots('CPU_frequency' , 'Price' , df)
#print_box_plots('Screen_Size_inch' , 'Price' , df)
#print_box_plots('Weight_pounds' , 'Price' , df)
#print(print_correlation('CPU_frequency' , 'Price' , df))
#print(print_correlation('Screen_Size_inch' , 'Price' , df))
#print(print_correlation('Weight_pounds' , 'Price' , df))

#print(df.describe())
#print(df.describe(include='object'))

#df_new = df[["GPU","CPU_core","Price"]]
#grouped_test1 = df_new.groupby(["GPU","CPU_core"] , as_index=False)["Price"].mean()
##print(grouped_test1)
#
#pivot_test = grouped_test1.pivot(index = "GPU" , columns = "CPU_core")
##print(pivot_test)
#
#fig, ax = plt.subplots()
#im = ax.pcolor(pivot_test, cmap='RdBu')
#
##label names
#row_labels = pivot_test.columns
##col_labels = pivot_test.index
##
##move ticks and labels to the center
#ax.set_xticks(np.arange(pivot_test.shape[1]) + 0.5, minor=False)
#ax.set_yticks(np.arange(pivot_test.shape[0]) + 0.5, minor=False)
#
##insert labels
#ax.set_xticklabels(row_labels, minor=False)
#ax.set_yticklabels(col_labels, minor=False)
#
#fig.colorbar(im)
#plt.show()

#for param in ['RAM_GB','CPU_frequency','Storage_GB_SSD','Screen_Size_inch','Weight_pounds','CPU_core','OS','GPU',#'Category']:
#    pearson_coef, p_value = stats.pearsonr(df[param], df['Price'])
#    print(param)
#    print("The Pearson Correlation Coefficient for ",param," is", pearson_coef, " with a P-value of P =", p_value)


