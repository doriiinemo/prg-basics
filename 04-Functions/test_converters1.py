
import converters

print('### Test converters')
print(f'Three meters is {converters.m_to_cm(3)}cm')
print(f'250 centimeters is {converters.cm_to_m(250)}m')
print(f'100 centimeters is {converters.cm_to_inches(100):.2f} inches')
print(f'5 feet 7 inches is {converters.feet_inches_to_cm(5, 7):.2f}cm')
