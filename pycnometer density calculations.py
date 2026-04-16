import pandas as pd


class pycnometer_density():
    def __init__(self,Liquid,pycnometer_Mass,pycnometer_Mass_Liquid,pycnometer_volume):
        """

        """
        self.Liqud = Liquid
        self.pycnometer_Mass = pycnometer_Mass
        self.pycnometer_Mass_Liquid = pycnometer_Mass_Liquid
        """the volume of pycnometer is constant for all test"""
        self.pycnometer_volume = pycnometer_volume
    
    # Mass calculation
    def Mass(self):
        return self.pycnometer_Mass_Liquid - self.pycnometer_Mass
    
    # Density Calculatin
    def Density(self):
        return self.Mass() / self.pycnometer_volume

    # Specific Grivity Calculation
    def Specific_Grivity(self,density_water = 1):
        return self.Density() / density_water
   
 
#================
# Example Data
#================
tests =[pycnometer_density("Brine",50,82.5,25),
       pycnometer_density("Brine",50,82,25),
       pycnometer_density("Brine",50,83,25)]

#================
# Create Data Frame
#================
results = []
for i,test in enumerate(tests,start=1):
    results.append({
        'Test' : i,
        "liquid" : test.Liqud,
        "mass (g)" : test.Mass(),
        "Density (g/cm3)" : test.Density(),
        "Specific Gravity" : test.Specific_Grivity(),
    })

df = pd.DataFrame(results)
Average_Density = round(df['Density (g/cm3)'].mean(),3)
df['Absolute Error'] = abs(df['Density (g/cm3)'] - Average_Density)

# save data
df.to_csv("Resaults.csv",index=False)