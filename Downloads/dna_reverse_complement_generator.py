# -*- coding: utf-8 -*-
"""DNA REVERSE  COMPLEMENT GENERATOR.ipynb"""


def compl_strand():
  data=input('enter_the_DNA:')
  complementary=''
  for i in data:
    if(i=='A'):
      complementary+='T'

    elif(i=='T'):
      complementary+='A'
    elif(i=='G'):
      complementary+='C'
    elif(i=='C'):
      complementary+='G'

  b=complementary[::-1]
  return b

print(compl_strand())