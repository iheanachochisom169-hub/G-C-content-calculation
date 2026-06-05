#A python code to calculate the G_C content in a DNA sequnece
DNA_seq=str(input("Please enter your DNA sequence below: \n")).upper()
print(DNA_seq)

"""Calculating the G_C content
    GC=(G+C)/(A+G+T+C) * 100
"""
A=DNA_seq.count("A")
G=DNA_seq.count("G")
T=DNA_seq.count("T")
C=DNA_seq.count("C")
print(G,C)
GC_count=round((G+C)/(A+G+T+C)*100, 2)
print("The G_C content in the DNA sequence is: \n{0} %".format(GC_count))