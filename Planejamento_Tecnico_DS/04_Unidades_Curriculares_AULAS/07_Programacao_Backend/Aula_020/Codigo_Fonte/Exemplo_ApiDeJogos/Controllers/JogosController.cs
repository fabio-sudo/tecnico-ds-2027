using Exemplo_ApiDeJogos.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace Exemplo_ApiDeJogos.Controllers
{
    [ApiController]
    [Route("api/jogos")]
    public class JogosController : ControllerBase
    {
        private List<Jogo> jogos = new List<Jogo>
        {
            new Jogo(1, "Pista Molhada", "Corrida", 42),
            new Jogo(2, "Vila dos Blocos", "Construção", 180),
            new Jogo(3, "Último Pênalti", "Futebol", 95)
        };

        [HttpGet]
        public List<Jogo> Listar(string? estilo)
        {
            if (estilo == null)
            {
                return jogos;
            }

            return jogos.Where(jogo => jogo.Estilo == estilo).ToList();
        }

        [HttpGet("{id}")]
        public ActionResult<Jogo> Buscar(int id)
        {
            Jogo? achado = jogos.FirstOrDefault(jogo => jogo.Id == id);

            if (achado == null)
            {
                return NotFound();
            }

            return Ok(achado);
        }
    }
}
