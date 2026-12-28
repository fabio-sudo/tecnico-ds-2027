// AT07 — Complete o POST dos jogadores.
// Em cada item, tire as duas barras (//) de UMA das linhas: a certa. Escolha nos quatro itens antes de executar.
using AT07_CompleteOPost.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace AT07_CompleteOPost.Controllers
{
    [ApiController]
    [Route("api/jogadores")]
    public class JogadoresController : ControllerBase
    {
        // 1. O número da próxima ficha. Ele não pode voltar ao 7 a cada pedido
        //private int proximoId = 7;
        //private static int proximoId = 7;

        private static List<Jogador> jogadores = new List<Jogador>
        {
            new Jogador(1, "Bia", "Azul", "Ala", 3),
            new Jogador(2, "Caio", "Azul", "Pivô", 5),
            new Jogador(3, "Duda", "Verde", "Fixo", 1),
            new Jogador(4, "Enzo", "Laranja", "Gol", 0),
            new Jogador(5, "Iara", "Roxo", "Ala", 4),
            new Jogador(6, "Léo", "Verde", "Ala", 2)
        };

        // 2. Este método cria: qual é a etiqueta?
        //[HttpPost]
        //[HttpGet]
        public ActionResult<Jogador> Inscrever(NovoJogador novo)
        {
            // 3. O jogador nasce com os dados da ficha, na ordem do construtor: id, nome, time, posição e gols
            //Jogador jogador = new Jogador(proximoId, novo.Time, novo.Nome, novo.Posicao, 0);
            //Jogador jogador = new Jogador(proximoId, novo.Nome, novo.Time, novo.Posicao, 0);
            jogadores.Add(jogador);
            proximoId++;

            // 4. A resposta de quem criou
            //return Created($"/api/jogadores/{jogador.Id}", jogador);
            //return Ok(jogador);
        }

        [HttpGet]
        public List<Jogador> Listar()
        {
            return jogadores;
        }

        [HttpGet("{id}")]
        public ActionResult<Jogador> Buscar(int id)
        {
            Jogador? achado = jogadores.FirstOrDefault(jogador => jogador.Id == id);

            if (achado == null)
            {
                return NotFound();
            }

            return Ok(achado);
        }
    }
}
