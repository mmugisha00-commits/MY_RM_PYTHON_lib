# -*- coding: utf-8 -*-
"""
@author: Pieter.Spaepen@kuleuven.be

this file will generate sections of printout to be copy pasted in the R&M lib
a set of conventions can be found at the end of this file
"""

def add_new(listOfvar):
    #add_new('a b c')
    #clear the console in spyder
    print("\033[H\033[J") 
    varlist = listOfvar.split()
    string = '     '
    for s in varlist: string += ', _' + s + ' '
    string += ' ) =  \\'
    string += '\n-----------------------\n'
    string += "                +'"
    for s in varlist: string += ',' + s +' '
    string += "'\n-----------------------\n\n"
    for s in varlist: string += '      ,_' +s+ ":    '" +s+ "        # []'\\\n"
    string += '\n-----------------------\n\n'
    for s in varlist: string += '        self.' + s +'=self._' +s+ '\n'
    string += '\n-----------------------\n\n'
    string += '                  '
    for s in varlist: string += ',' +s+ '=None '
    string += '\n------------------------\n\n'
    for s in varlist: string += '                  ,self._' +s+ ':(' +s+ ' if ' +s+ ' is not None else self.' +s+ ')\\\n'
    print(string)
    

""" add a list of variabels, e.g.  
add_new('a b c')

In order to have proper display of functions when using the display command
we have to adhere to a set of naming conventions
naming conventions:
    use  _ to indicate a subscript e.g. P_max 
    use  __ to indacte a superscript e.g. P__s
    use  1 to indacte a '   e.g.  L' would be L__1
    if both super and subscripts are needed, use the superscript first e.g.  L__1_A would be L with supderscropt ' and subscript A
    for greek letters: spell them out e.g. alpha or beta
    for greek letters: if it is a capital letter -> first letter is a capital letter: Alpha or Beta
    
naming conventions for the function names:
    All expressions start with
        E
        chapter number
        _
        
    use the R&M numbering, we stick to  edition 6 of the Dutch book
    when multiple expressions can be found within the same equation formula
        use A, B etc    eg. E


"""


""" from ShaftConnection import ShaftConnection """


add_new('T_B T_A F_i p__1_Fmax mu_i T_U  T_I T_room S_m alpha_U alpha_I')


