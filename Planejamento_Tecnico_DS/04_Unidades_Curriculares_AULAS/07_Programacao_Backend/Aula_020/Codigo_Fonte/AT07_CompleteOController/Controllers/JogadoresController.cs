// AT07 — Complete o controller dos jogadores.
// Em cada item, tire as duas barras (//) de UMA das linhas: a certa. Escolha nos quatro itens antes de executar.
using AT07_CompleteOController.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace AT07_CompleteOController.Controllers
{
    [ApiController]
    [Route("api/jogadores")]
    public class JogadoresController : ControllerBase
    {
        private List<Jogador> jogadores = new List<Jogador>
        {
            new Jogador(1, "Bia", "Azul", "Ala", 3),
            new Jogador(2, "Caio", "Azul", "Pivô", 5),
            new Jogador(3, "Duda", "Verde", "Fixo", 1),
            new Jogador(4, "Enzo", "Laranja", "Gol", 0),
            new Jogador(5, "Iara", "Roxo", "Ala", 4),
            new Jogador(6, "Léo", "Verde", "Ala", 2)
        };

        // 1. O número do jogador vem no endereço: /api/jogadores/3
        //[HttpGet("id")]
        //[HttpGet("{id}")]
        public ActionResult<Jogador> Buscar(int id)
        {
            // 2. Procura UM jogador. Se não há ninguém com esse número, a resposta é null
            //Jogador? achado = jogadores.FirstOrDefault(jogador => jogador.Id == id);
            //Jogador? achado = jogadores.First(jogador => jogador.Id == id);

            if (achado == null)
            {
                // 3. Não achou ninguém
                //return Ok();
                //return NotFound();
            }

            return Ok(achado);
        }

        [HttpGet]
        public List<Jogador> Listar(string? time)
        {
            if (time == null)
            {
                return jogadores;
            }

            // 4. Só os jogadores do time pedido
            //return jogadores.Where(jogador => jogador.Time == time).ToList();
            //return jogadores.Where(jogador => jogador.Time != time).ToList();
        }
    }
}
