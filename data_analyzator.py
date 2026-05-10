import pandas as pd

class EmptyFileError(Exception):
  pass

class InvalidFileStructureError(Exception):
  pass

class DataAnalyzator:
  def __init__(self):
    self.structure = {'Участники гражданского оборота': 'str',
                      'Тип операции': 'str',
                      'Сумма операции': 'float64',
                      'Вид расчета': 'str',
                      'Место оплаты': 'str',
                      'Терминал оплаты': 'str',
                      'Дата оплаты': 'str',
                      'Время оплаты': 'str',
                      'Результат операции': 'str',
                      'Cash-back': 'str',
                      'Сумма cash-back': 'float64'}
             
  def load_file(self, file_name):
    error = 'Структура датафрейма НЕ соответствует ожидаемой:\n'
    try:
      df = pd.read_csv(file_name)
      if df.empty:
        raise EmptyFileError('Возникла следующая ошибка: Датафрейм пуст')
      structure_error = False
      if list(df.columns) != list(self.structure.keys()):
        error = error + f'- Названия столбцов не совпадают.\nОжидаемые: {list(self.structure.keys())}.\nФактические: {list(df.columns)}\n'
        structure_error = True
      else:
        for column, expected_type in self.structure.items():
          if str(df[column].dtype) != expected_type:
            error = error + f'- В столбце {column} тип данных не соответствует ожидаемому.\nОжидается: {expected_type}, Фактически: {df[column].dtype}\n'
            structure_error = True
      if structure_error:
        raise InvalidFileStructureError(error)
    except FileNotFoundError as e:
      print(f'Возникла следующая ошибка: {e}')
    else:
      print('Чтение датафрейма успешно завершено')