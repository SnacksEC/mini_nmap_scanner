#!/usr/bin/python3

import nmap
import os
os.system("clear")
print(r"""
██████╗ ██████╗ ███████╗
██╔══██╗██╔══██╗██╔════╝
██████╔╝██████╔╝█████╗  
██╔═══╝ ██╔══██╗██╔══╝  
██║     ██████╔╝███████╗
╚═╝     ╚═════╝ ╚══════╝

        >>> P B E <<<
""")
print("Lavoratorio de practica escaner de puertos automatico python (kali linux virtual box)")

host= input("[+] ingrese la ip objetivo, ")
output= ""
nm= nmap.PortScanner()
print("realizando escaneo inicial.....")
results=nm.scan(hosts=host, arguments="-sT -Pn -n -T3")
puertos_abiertos="-p "
#print(results)
line = "Host : %s" % host
print(line)
output += line + "\n"
line = "State : %s" % nm[host].state()
print(line)
output += line + "\n"
for proto in nm[host].all_protocols():
    print("Protocol : %s" % proto)
    lport = nm[host][proto].keys()
    sorted(lport)
    for port in lport:
        state=nm[host][proto][port]["state"]
        line = "port : %s\tstate : %s" % (port,state)
        print(line)
        output += line + "\n"
        if state=="open":
            puertos_abiertos= puertos_abiertos+" "+str(port)
        else:
            puertos_abiertos= puertos_abiertos+","+str(port) 
print("puertos abiertos: "+puertos_abiertos+" " +str(port))

#Hacer escaneo de los puertos abiertos usando scripts

choice=input("Desea usar los scripts (-sC) en puertos seleccionados (Y/N): ").upper()
if choice=="Y":

    print("puertos detectados en el escaneo inicial")
    print(puertos_abiertos)

    selected_ports=input("seleccione los puertos que usara con los scripts usando comas ejemplo (21,443,80): ")
    print("realizando escaneo con scripts (-sC.....)")

    nm.scan(hosts=host, arguments="-sT -n -T4 -sV -p"+ selected_ports)

    print("resultado del segundo escaneo con scripts")

    for proto in nm[host].all_protocols():
        lport = nm[host][proto].keys()

        for port in lport:
            line = "\n--- Puerto %s ---" % port
            print(line)
            output += line + "\n"
            info=nm[host][proto][port]

            for key, value in info.items():
                line = f"{key:10}: {value}"
                print(line)
                output += line + "\n"

#GUARDADO 

save = input("¿Desea guardar el resultado en un archivo? (Y/N): ").upper()

if save == "Y":
    filename = input("Nombre del archivo (ej: resultado.txt): ")
    with open(filename, "w") as f:
        f.write(output)
    print("Resultado guardado correctamente.")





            