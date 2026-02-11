import pandas as pd

Ipl_Data = {'Team': ['Riders', 'Riders', 'Devils', 'Devils', 'Kings',
   'kings', 'Kings', 'Kings', 'Riders', 'Royals', 'Royals', 'Riders'],
   'Rank': [1, 2, 2, 3, 3,4 ,1 ,1,2 , 4,1,2],
   'Year': [2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015,2017],
   'Points':[876,789,863,673,741,812,756,788,694,701,804,690]}
Df1 = pd.DataFrame(Ipl_Data)
print(Df1)

g = Df1.groupby('Year')

print(g,type(g))

#show grouped data
for year, data in g:
    print(f"\nYear: {year}")
    print(data)
    