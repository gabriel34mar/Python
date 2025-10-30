P_Ron= .4
P_Coca= .3
P_Coca_y_Ron=.2

P_Ron_Dado_Coca= P_Coca_y_Ron/P_Coca
P_Coca_Dado_Ron=P_Coca_y_Ron/P_Ron
print("P(A|B): ",round(P_Ron_Dado_Coca,2))
print("P(B|A):" ,P_Coca_Dado_Ron)
T_totales=200
T_Bistec= 80/T_totales
T_Pastor=70/T_totales
T_Tripa=50/T_totales
P_Bistec_Pastor= 40/70
P_Pastor_Bistec= 40/80
print("P(A|B)",round(P_Bistec_Pastor,2))
print("P(B|A)",P_Pastor_Bistec )
