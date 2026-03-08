"""
File: numv_conv.py
Project: number_conversions
File Created: Sunday, 8th March 2026 1:16:06 PM
Author: #TODO: Add author name
Email: TODO: Add author email
Version: 1.0.0
Brief: <<brief>>
-----
Last Modified: Sunday, 8th March 2026 1:19:56 PM
Modified By: #TODO: Add author name
-----
Copyright ©2026 #TODO: Add author name
"""

class dsd:
    def __init__(self,dec):
        self.dec = dec  
        self.hex = list(range(10))
        self.hex.extend("ABCDEF")

    def conv_num(self, div:int):
        dec = self.dec
        hex = self.hex
        result = ""
        
        while dec:
            result += str(hex[dec % div])
            dec = int(dec / div)
            
        res = [result[-1 - i] for i in range(len(result))]
        res1 = ""
        for i in res:
            res1 += i

        print(f"Ox{res1}")
        
    def dec2hex(self):
        self.conv_num(16)

    def dec2bin(self):
        self.conv_num(2)
    

if __name__ == "__main__":
    num_conv = dsd()
    num_conv.dec2hex(757)
