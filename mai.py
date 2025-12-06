studentdata = {'id1':
    {'name':['sara'],
     'class':['v'],
     'subjectintegration':['englsh,math,science']
     },
    'id2':
        {'name':['david'],
         'class':['v'],
         'subjectintegration':['english,math,science']
         },
        'id3':
             {'name':['sara'],
              'class':['v'],
              'subjectintegration':['english,math,science']
              },
             'id4':
                 {'name':['surya'],
                  'class':['v'],
                  'subjectintegration': ['english,math,science']
                  },
                }

result = {}
for key,value in studentdata.items():
    if value not in result.values():
        result[key] = value
        
print(result)