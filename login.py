#meie ülesanne on luua lihtne vorm kasutaja andmete kontrollimiseks – nimelt kasutajanime ja parooli kontroll.

username = input("Sisesta kasutajanimi:")
password = input("Sisesta parool:")

#or
if username != "Tudeng" or password != "0000":
    print("Access denied!")
else:
    print("Welcome!")


# if username == "user":
#     if password == "0000":
#         print("Welcome!")
#     else:
#         print("Access denied!")
# else:
#     print("Access denied!")

# #and 

# if username == "Tudeng" and password == "0000":
#     print("Welcome!")
# else:
#     print("Access denied!")