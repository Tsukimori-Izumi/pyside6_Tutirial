import sys
from PySide6.QtWidgets import QApplication, QLabel

app = QApplication(sys.argv)    #インスタンスの生成
label = QLabel("Hello World!")  #ラベルの作成
label.show()    #ラベルの表示
app.exec()