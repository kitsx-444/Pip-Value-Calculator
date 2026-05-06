pair_name = input('Pair Name: ')
exchange_rate = float(input('Exchange Rate: '))
lot_size = 100000
pip_size = 0.0001

pip_value = (pip_size / exchange_rate)* lot_size

print('---Pip Value Calculator---')
print(f'Pair: {pair_name}')
print(f'Exchange Rate: {exchange_rate}')
print(f'Pip Value Per Std Lot: ${round(pip_value, 2)}')

