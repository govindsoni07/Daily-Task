import numpy as np

products=np.array(["Laptop", 
                   "Mobile", 
                   "Tablet", 
                   "Headphones"])


sales=np.array([[10, 12, 15, 8, 14],
                [20, 18, 25, 22, 30],
                [5, 8, 10, 7, 12],
                [15, 20, 18, 25, 22]])



price=np.array([50000, 
                20000, 
                15000, 
                3000])

#total sales

total_sales=np.sum(sales,axis=1)
print("Total sales : ",total_sales)

# revenue of each procucts
revenue=total_sales*price
print("Revenue : ",revenue)

#avg daily sales
avg_sales=np.mean(sales,axis=1)
print("Avg sales : ",avg_sales)

#best selling products
best_sell=np.argmax(total_sales)
print("Best selling prods : ",products[best_sell])

#lowest selling products
low_sell=np.argmin(total_sales)
print("Lowest sales prods : ",products[low_sell])

#daily total sales
daily_sales=np.sum(sales,axis=0)
print("Daily sales : ",daily_sales)