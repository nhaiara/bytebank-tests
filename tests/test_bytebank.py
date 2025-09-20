from codigo.bytebank import Funcionario


class TestClass:
    def test_quando_idade_recebe_13_03_2000_deve_retornar_25(self):
        entrada = "13/03/2000"
        esperado = 25
        resultado = Funcionario('Teste', entrada, '1111').calcula_idade()
        assert resultado == esperado, f"Esperado {esperado}, mas obteve {resultado}"
    
    def test_quando_idade_recebe_01_01_2003_deve_retornar_22(self):
        entrada = "01/01/2003"
        esperado = 22
        resultado = Funcionario('Teste', entrada, '1111').calcula_idade()
        assert resultado == esperado, f"Esperado {esperado}, mas obteve {resultado}"

    