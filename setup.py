from setuptools import setup,find_packages

setup(
    name='shunya',  #表示される名前
    version='0.1',
    packages=find_packages(), #__init__があるディレクトリを探してディレクトリをインストール
    

)

"""
    もし、__init__があるディレクトリが複数あるとそれぞれが別パッケージとしてインストールされる

    project/
    |- shunya/
    |    |-__init__.py
    |    |-shunya1/
    |          |-....

       ↓
    site-packages/
    |- shunya/
        |-__init__.py
        |-shunya1/
              |-....


    """