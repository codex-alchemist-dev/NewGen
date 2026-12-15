# Schroeder frequency f_s = 2000*sqrt(T60/V): below it, room modes are sparse (wave regime); above, ray/statistical acoustics hold.
rooms={"car cabin 3 m3, T60 0.08":(3,0.08),"small bedroom 30 m3, T60 0.4":(30,0.4),"living room 60 m3, T60 0.5":(60,0.5),
"studio 150 m3, T60 0.3":(150,0.3),"game hall 2,000 m3, T60 1.2":(2000,1.2),"cathedral 20,000 m3, T60 4":(20000,4)}
for k,(V,T) in rooms.items():
    print(f"{k:34s} f_s = {2000*(T/V)**0.5:7.0f} Hz")
