INSERT INTO Conversa (id, data_hora, nome)
VALUES (?, ?, ?);

INSERT INTO Resposta (id, id_conversa, data_hora)
VALUES (?, ?, ?);

--   Valores a serem inseridos pelo modelo de negocios