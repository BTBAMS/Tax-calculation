filing = input("Enter your filing status ((0) Single, (1) Married Filing Jointly, (2) Married Filing Separately, (3) Head of Household): ")
taxable = float(input("Enter the taxable income amount: "))
if filing == "0":
    if taxable <= 8350:
        tax = taxable * 0.10
    elif taxable <= 33950:
        tax = 835 + (taxable - 8350) * 0.15 
    elif taxable <= 82250:
        tax = 4675 + (taxable - 33950) * 0.25  #33950-8350=25600, 4675=835+(25600*0.15)
    elif taxable <= 171550:
        tax = 16750 + (taxable - 82250) * 0.28  #82250-33950=48300, 16750=4675+(48300*0.25)
    elif taxable <= 372950:
        tax = 41754 + (taxable - 171550) * 0.33  #171550-82250=89300, 41754=16750+(89300*0.28)  
    else:
        tax = 108216 + (taxable - 372950) * 0.35  #372950-171550=201400, 108216=41754+(201400*0.33)

elif filing == "1":
    if taxable <= 16700:
        tax = taxable * 0.10
    elif taxable <= 67900:
        tax = 1670 + (taxable - 16700) * 0.15 
    elif taxable <= 137050:
        tax = 9360 + (taxable - 67900) * 0.25  #67900-16700=51200, 9360=1670+(51200*0.15)
    elif taxable <= 208850:
        tax = 26637.50 + (taxable - 137050) * 0.28  #137050-67900=69150, 26637.50=9360+(69150*0.25)
    elif taxable <= 372950:
        tax = 46743.50 + (taxable - 208850) * 0.33  #208850-137050=71800, 46743.50=26637.50+(71800*0.28)  
    else:
        tax = 101578.50 + (taxable - 372950) * 0.35  #372950-208850=164100, 101578.50=46743.50+(164100*0.33)

elif filing == "2":
    if taxable <= 8350:
        tax = taxable * 0.10
    elif taxable <= 33950:
        tax = 835 + (taxable - 8350) * 0.15 
    elif taxable <= 68525:
        tax = 4680 + (taxable - 33950) * 0.25  #33950-8350=25600, 4680=835+(25600*0.15)
    elif taxable <= 104425:
        tax = 13318.75 + (taxable - 68525) * 0.28  #68525-33950=34575, 13318.75=4680+(34575*0.25)
    elif taxable <= 186475:
        tax = 23371.75 + (taxable - 104425) * 0.33  #104425-68525=35900, 23371.75=13318.75+(35900*0.28)  
    else:
        tax = 50789.25 + (taxable - 186475) * 0.35  #186475-104425=82050, 50789.25=23371.75+(82050*0.33)

elif filing == "3": 
    if taxable <= 11950:
        tax = taxable * 0.10
    elif taxable <= 45500:
        tax = 1195 + (taxable - 11950) * 0.15 
    elif taxable <= 117450:
        tax = 6227.50 + (taxable - 45500) * 0.25  #45500-11950=33550, 6227.50=1195+(33550*0.15)
    elif taxable <= 190200:
        tax = 24393.75 + (taxable - 117450) * 0.28  #117450-45500=71950, 24393.75=6227.50+(71950*0.25)
    elif taxable <= 372950:
        tax = 44203.75 + (taxable - 190200) * 0.33  #190200-117450=72750, 44203.75=24393.75+(72750*0.28)  
    else:
        tax = 109587.75 + (taxable - 372950) * 0.35  #372950-190200=182750, 109587.75=44203.75+(182750*0.33)
else:
    tax = 0
    print("Error: invalid filing status")
if tax != 0:
    print(f"The tax is: ${tax:.2f}") #formatted to 2 decimal places  