import numpy as np 
#daily sales of burger juice biryani and pizza
sales_data = np.array([[1,20000,3000,4000,4000], #Rehan's restaurant
                      [2,2500,3000,1900,1450], #Ali's restaurant
                      [3,1400,1200,1100,1600], #Noman's restaurant
                      [4,1900,1300,1050,1220],  #Faizan's restaurant
                      [5,1700,1590,1330,1410]])  #Mohsin's restaurant

#average sale of every restaurant
print("Each restaurant's average sale : ", np.mean(sales_data[:, 1:], axis = 1))
print("Cummulative sum of each restaurant :\n " , np.cumsum(sales_data[:, 1:] ,axis = 1))
# we see cumulative sum's graph in matloptlib session
print("=====================================")
print(np.sum(sales_data[:, 4:]))