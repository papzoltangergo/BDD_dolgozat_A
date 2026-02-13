Feature: Number range
Mint felhasználó   Szeretném ellenőrizni, hogy egy szám egy adott tartományban van-e 


Scenario Outline: It is in range or not in range
Given number is "<number>" 
And minimum value is "<min_v>"
And maximum value is "<max_v>"
When I ask whether it's in range
Then I should be told "<answer>"

Examples:
| number|min_v |max_v| answer|
| 50    | 0    | 100 | True  |
| -5    | 0    | 100 | False |
| 150   | 0    | 100 | False |
| 0     | 0    | 100 | True  |
| 100   | 0    | 100 | True  |
| 3.5   | 0    | 5   | True  |
| -2.7  | 0    | 5   | False |
| -75   | -100 | -50 | True  |