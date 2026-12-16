# TH4: fan law L_W change = 50*log10(N2/N1) (G); heat removal ~ airflow^0.8 (A); airflow ~ rpm (G)
base_cap=30.0
for room in (35,40,45,50):
    for margin in (0,3,6):
        allow=max(0,(room-margin)-base_cap)
        r=10**(allow/50); h=r**0.8
        print(f"room {room} dBA, tonal margin {margin} dB: allowance +{allow:4.1f} dB -> rpm x{r:.2f}, heat removal +{(h-1)*100:4.0f} %")
