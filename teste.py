import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QMenuBar,
    QCheckBox,
    QMenu,
    QSizePolicy,
)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

estilo_cores = {"vermelho_fraco": "#ff3b34", "azul_fraco": "#347bff"}


class JurosCompostosApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculadora de Juros Compostos")
        self.setStyleSheet("background-color: #202020; color: white;")
        self.initUI()

    def initUI(self):
        self.input_valorInicial = QLineEdit()
        self.input_valorMensal = QLineEdit()
        self.input_taxaJurosAnual = QLineEdit()
        self.input_taxaJurosMensal = QLineEdit()
        self.input_periodo = QLineEdit()
        self.chk_reaplicarJuros = QCheckBox(text="Reaplicar Juros")

        for field in [
            self.input_valorInicial,
            self.input_valorMensal,
            self.input_taxaJurosAnual,
            self.input_taxaJurosMensal,
            self.input_periodo,
        ]:
            field.setPlaceholderText("0")
            field.setStyleSheet(
                """
                                padding: 5px;
                                border-radius: 5px;
                                background-color: white; 
                                color: black;
                                """
            )

        grid = QGridLayout()
        grid.addWidget(QLabel("Investimento Inicial:"), 0, 0)
        grid.addWidget(self.input_valorInicial, 0, 1)

        grid.addWidget(QLabel("Valor Mensal:"), 1, 0)
        grid.addWidget(self.input_valorMensal, 1, 1)

        grid.addWidget(QLabel("Taxa de Juros %(anual):"), 2, 0)
        grid.addWidget(self.input_taxaJurosAnual, 2, 1)

        grid.addWidget(QLabel("Taxa de Juros %(mensal):"), 3, 0)
        grid.addWidget(self.input_taxaJurosMensal, 3, 1)

        grid.addWidget(QLabel("Período (anos):"), 4, 0)
        grid.addWidget(self.input_periodo, 4, 1)

        grid.addWidget(self.chk_reaplicarJuros, 5, 0)

        # Botões
        btn_calcular = QPushButton("Calcular")
        btn_calcular.clicked.connect(self.btn_click)
        btn_calcular.setStyleSheet(
            f"""
                                   background-color: {estilo_cores['vermelho_fraco']};
                                   color: white;
                                   padding: 10px;
                                   border-radius: 10px;
                                   """
        )

        btn_limpar = QPushButton("Limpar")
        btn_limpar.clicked.connect(self.clear_fields)
        btn_limpar.setStyleSheet(
            """
                                 background-color: white;
                                 color: gray;
                                 padding: 10px;
                                 border-radius: 10px;
                                 """
        )

        hbox_buttons = QHBoxLayout()
        hbox_buttons.addWidget(btn_calcular)
        hbox_buttons.addWidget(btn_limpar)

        # Resultado
        self.label_valorTotalAplicado = QLabel("Valor total aportado:")
        self.label_valorTotalJuros = QLabel("Valor total juros:")
        # self.label_taxaJuros = QLabel("Taxa de Juros(anual)%:")
        # self.label_periodo = QLabel("Tempo de Aplicação:")
        self.label_valorTotal = QLabel("Valor Total:")
        arrayLabels = [
            self.label_valorTotalAplicado,
            self.label_valorTotalJuros,
            # self.label_taxaJuros,
            # self.label_periodo,
            self.label_valorTotal,
        ]

        self.label_resultadoValorTotalAplicado = QLabel()
        self.label_resultadoValorTotalJuros = QLabel()
        # self.label_resultadoTaxaJuros = QLabel()
        # self.label_resultadoPeriodo = QLabel()
        self.label_resultadoValorTotal = QLabel()
        arrayLabelsResultado = [
            self.label_resultadoValorTotalAplicado,
            self.label_resultadoValorTotalJuros,
            # self.label_resultadoTaxaJuros,
            # self.label_resultadoPeriodo,
            self.label_resultadoValorTotal,
        ]

        contador = 0
        self.layout_resultado = QGridLayout()
        self.layout_resultado.setHorizontalSpacing(0)
        for i in arrayLabels:
            i.setAlignment(Qt.AlignmentFlag.AlignRight)
            i.setStyleSheet(
                f"""
                            background-color:{estilo_cores['azul_fraco']};
                            color:white;
                            padding:10px;
                            border-top-left-radius: 10px;
                            border-bottom-left-radius: 10px;
                            """
            )
            i.setSizePolicy(
                QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed
            )  # tamanho mínimo horizontal
            self.layout_resultado.addWidget(i, contador, 0)
            # print(i, f'contador: {contador}')
            contador += 1

        contador = 0
        for i in arrayLabelsResultado:
            i.setStyleSheet(
                f"""
                            background-color:white;
                            color:black;
                            padding:10px;
                            border-top-right-radius: 10px;
                            border-bottom-right-radius: 10px;
                            """
            )
            i.setSizePolicy(
                QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed
            )  # tamanho mínimo horizontal
            self.layout_resultado.addWidget(i, contador, 1)
            # print(i, f'contador: {contador}')
            contador += 1

        self.layoutBox = QVBoxLayout()
        self.layoutBox.addLayout(grid)
        self.layoutBox.addLayout(hbox_buttons)

        self.setLayout(self.layoutBox)
        self.adjustSize()

        largura = self.width()
        print("largura: ", largura)
        self.setMinimumSize(largura, 300)
        self.setMaximumWidth(350)
        self.resize(350, self.height())

        # Barra de Menu
        menu_bar = QMenuBar(self)
        menu_editar = QMenu("Editar", self)
        menu_editar.addAction("New File")
        menu_editar.addAction("Open File")
        menu_editar.addAction("Edit File")
        menu_bar.addMenu(menu_editar)
        self.layoutBox.setMenuBar(menu_bar)

    def formatar_numero(self, numero):
        try:
            # print('numero: ', numero)
            numero_formatado = (
                format(numero, "_.2f").replace(".", ",").replace("_", ".")
            )
            # print('numero formatado: ', numero_formatado)
            return numero_formatado
        except:
            return format(0, "_.2f").replace(".", ",").replace("_", ".")

    def clear_fields(self):
        self.input_valorInicial.clear()
        self.input_valorMensal.clear()
        self.input_taxaJurosAnual.clear()
        self.input_periodo.clear()

    def calcular(self):
        try:
            aplicaçao_inicial = float(self.input_valorInicial.text() or 0)
            aplicacao_mensal = float(self.input_valorMensal.text() or 0)
            taxaJuros = float(self.input_taxaJurosAnual.text() or 0)
            periodo = float(self.input_periodo.text() or 1)

            if periodo < 1:
                periodo = 1

            porcentagemRendimento = (taxaJuros / 12) / 100
            # print(f'({taxaJuros}/12)/100 = {(taxaJuros/12)/100}')
            valorAplicado = aplicaçao_inicial

            valorTotalAporte = aplicaçao_inicial
            valorAplicadoJuros = 0
            valorRendimento = 0
            rendimentoTotal = 0
            totalJuros = 0
            anos = 0
            meses = 0

            while anos < periodo:
                # print(f'''valor aplicado = {self.formatar_numero(valorAplicado)} + {self.formatar_numero(aplicacao_mensal)} + {self.formatar_numero(valorRendimento)} = {self.formatar_numero(valorAplicado+aplicacao_mensal+valorRendimento)}''')
                valorAplicado += aplicacao_mensal + valorRendimento

                # print(f'''valor Rendimento = {self.formatar_numero(valorAplicado)} x {self.formatar_numero(porcentagemRendimento)} = {self.formatar_numero(valorAplicado*porcentagemRendimento)}''')
                valorRendimento = valorAplicado * porcentagemRendimento

                valorTotalAporte += aplicacao_mensal

                valorAplicadoJuros = valorAplicado

                # print(f'''valor Aplicado c/ juros = {self.formatar_numero(valorAplicado)} + {self.formatar_numero(valorRendimento)} = {self.formatar_numero(valorAplicado+valorRendimento)}''')
                rendimentoTotal = valorAplicado + valorRendimento

                # print('')
                valorAplicado = valorAplicadoJuros

                meses = meses + 1
                totalJuros += valorRendimento

                if meses == 12:
                    anos = anos + 1
                    meses = 0

                # print(
                #     f"""
                #       anos: {anos},
                #       meses: {meses},
                #       valor aplicado: {valorAplicadoJuros:.2f},
                #       juros mensal: {valorRendimento:.2f},
                #       rendimento: {rendimentoTotal:.2f},
                #       total juros: {totalJuros:.2f}
                #       taxa de juros mensal: {porcentagemRendimento:.2f}%
                #       taxa de juros anual: {taxaJuros:.2f}%"""
                # )

            result = {
                "anos": anos,
                "meses": meses,
                "valorTotalAporte": valorTotalAporte,
                "valorAplicadoJuros": valorAplicadoJuros,
                "valorRendimento": valorRendimento,
                "rendimentoTotal": rendimentoTotal,
                "totalJuros": totalJuros,
                "porcentagemRendimento": porcentagemRendimento,
                "taxaJuros": taxaJuros,
            }
            # print('result: ',result)↓

            # print(f'anos: {anos}, meses:  {meses}, valor total: {rendimentoTotal:.2f}, valor aplicado: {valorAplicado}, valor rendimento: {valorRendimento:.2f}')

            return result
        except ValueError:
            return "Dados incompletos para cálculo!"

    contador_btnClick = 0

    def btn_click(self):
        if self.contador_btnClick == 0:
            self.layoutBox.addLayout(self.layout_resultado)
            self.layout_resultado.setContentsMargins(0, 20, 0, 0)

            self.setLayout(self.layoutBox)
            # print("estrutura criada com sucesso")
            self.contador_btnClick += 1
            self.setMaximumSize(350, 500)
            self.resize(350, 500)
        else:
            # print("estrutura ja criada")
            pass
        result = self.calcular()
        # print(result)
        self.label_resultadoValorTotalAplicado.setText(
            f"R$ {self.formatar_numero(result['valorTotalAporte'])}"
        )
        self.label_resultadoValorTotalJuros.setText(
            f"R$ {self.formatar_numero(result['totalJuros'])}"
        )
        # self.label_resultadoTaxaJuros.setText(f'{self.formatar_numero(result['taxaJuros'])}%')
        # self.label_resultadoPeriodo.setText(f'{result['anos']} anos e {result['meses']} meses')
        self.label_resultadoValorTotal.setText(
            f"R$ {self.formatar_numero(result['rendimentoTotal'])}"
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = JurosCompostosApp()
    janela.show()
    sys.exit(app.exec())
