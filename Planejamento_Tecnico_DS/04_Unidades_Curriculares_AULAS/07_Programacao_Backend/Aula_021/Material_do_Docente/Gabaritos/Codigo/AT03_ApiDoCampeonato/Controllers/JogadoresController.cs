using ApiDoCampeonato.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace ApiDoCampeonato.Controllers
{
    [ApiController]
    [Route("api/jogadores")]
    public class JogadoresController : ControllerBase
    {
        private static int proximoId = 7;

        private static List<Jogador> jogadores = new List<Jogador>
        {
            new Jogador(1, "Bia", "Azul", "Ala", 3),
            new Jogador(2, "Caio", "Azul", "Pivô", 5),
            new Jogador(3, "Duda", "Verde", "Fixo", 1),
            new Jogador(4, "Enzo", "Laranja", "Gol", 0),
            new Jogador(5, "Iara", "Roxo", "Ala", 4),
            new Jogador(6, "Léo", "Verde", "Ala", 2)
        };

        [HttpGet]
        public List<Jogador> Listar(string? time)
        {
            if (time == null)
            {
                return jogadores;
            }

            return jogadores.Where(jogador => jogador.Time == time).ToList();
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

        [HttpPost]
        public ActionResult<Jogador> Inscrever(NovoJogador novo)
        {
            Jogador jogador = new Jogador(proximoId, novo.Nome, novo.Time, novo.Posicao, 0);
            jogadores.Add(jogador);
            proximoId++;

            return Created($"/api/jogadores/{jogador.Id}", jogador);
        }
    }
}
