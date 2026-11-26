###-------------------------------Problem Statement-----------------------------###
# ###'''Creat a predictive model using GRADIENT BOOSTING to forecast housing pricess based on various
# ### Features such as square footage , numbner of bedrooms, number of bathroom and location.'''
# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.ensemble import GradientBoostingRegressor
# from sklearn.metrics import mean_squared_error
# data={'Square_Footage':[1500,2000,1200,1800,1350],
#       'NUmber_Bed_rooms':[3,4,3,3,2],'Bathrooms':[2.5,3,1.5,5,2],
#       'Location':['rural','city','urban','city','rural'],
#       'Pricess':[100000,150000,164000,500000,350000]}
# df= pd.DataFrame(data)
# # print(df)
# df = pd.get_dummies(df,columns=['Location'])
# x= df.drop('Pricess',axis=1)
# y= df['Pricess']
# x_train,x_test,y_train,y_test= train_test_split(x,y,test_size=0.2,random_state=42)
# model= GradientBoostingRegressor()
# model.fit(x_train,y_train)
# y_pred= model.predict(x_test)
# print(y_pred)
# mse = mean_squared_error(y_test,y_pred)
# print(mse)
# print('Enter the Detils for house prediction: ')
# sq_foot = float(input('Square footage: '))
# bedroom= int(input(' NO. of bedroom: '))
# Bathroom = float(input('No. of bathroom: '))
# Location= input('location rural/city/urban (0/1/2): ')
# input_location = [0,0,0]
# if Location == 'rural':
#     input_location[0]=1
# elif Location=='city':
#     input_location[1]=1
# elif Location=='urban':
#     input_location[2]=1
# user_input= pd.DataFrame({'Square_Footage':[sq_foot],
#       'NUmber_Bed_rooms':[bedroom],'Bathrooms':[Bathroom],
#       'Location_city':[input_location[1]],'Location_rural':[input_location[0]],'Location_urban':[input_location[2]]})
# predicted_price=model.predict(user_input)
# print(f'Your House price is: {predicted_price[0]}')