#import パッケージディレクトリ名を実行するとそのあとに実行される
"""
from shunya.shunya1 import * ダメなやり方（絶対インポート）
        ↑
    site-packagesに入ったディレクトリ名
"""
from .shunya1 import *

"""
コマンド
import shunya(ディレクトリ名)→sys.pathから、packageを探索して、importして、__init__を実行

__init__.pyのなか
from .shunya1 import *→同じ場所から下を

！！もしfrom shunya.shunya1 import *なら、sys.pathから、packageを探索することから始まる

↓によって
コマンド
import shunya→__init__にあるfrom .shunya1 import *によってこれ以降省略できる
shunya.aaa()→from .shunya1 import *を書いてない場合shunya.shunya1.aaa()となってしまう
                                   　　　　　　　　　　　　 ↑
                                　　　　　　　　　　　　省略できる

"""