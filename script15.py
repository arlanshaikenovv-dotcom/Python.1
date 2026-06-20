import pandas as pd
#F1 = pd.read_excel('F1.xlsx') ?
F1 = pd.DataFrame({"Name":["Max Verstappen", "Lando Norris", "Oscar Piastri" ],
                  "Points":["421", "420", "410"],
                  "Position":["1st", "2nd", "3rd"]})
print(F1)
RedBull = pd.DataFrame( {"Name":["Max Verstappen", "Yuki Tsunoda" ],
                        "Points":["421", "30"],
                        "Position":["1st", "15th"],})
print(RedBull)

import