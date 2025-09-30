Feature: Login and Buy Something
 
  Scenario: Login with database
    Given que abro la página
    When inicio sesión con el usuario y busco un articulo
    Then compro el articulo