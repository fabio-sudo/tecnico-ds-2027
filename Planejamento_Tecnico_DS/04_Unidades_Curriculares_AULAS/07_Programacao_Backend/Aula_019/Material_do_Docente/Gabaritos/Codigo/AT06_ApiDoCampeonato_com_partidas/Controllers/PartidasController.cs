using ApiDoCampeonato.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace ApiDoCampeonato.Controllers
{
    [ApiController]
    [Route("api/partidas")]
    public class PartidasController : ControllerBase
    {
        private List<Partida> partidas = new List<Partida>
        {
            new Partida(1, "Azul", 3, "Verde", 1),
            new Partida(2, "Laranja", 2, "Roxo", 0),
            new Partida(3, "Verde", 2, "Laranja", 2)
        };

        [HttpGet]
        public List<Partida> Listar()
        {
            return partidas;
        }

        [HttpGet("empates")]
        public List<Partida> Empates()
        {
            return partidas.Where(partida => partida.GolsDaCasa == partida.GolsDoVisitante).ToList();
        }
    }
}
