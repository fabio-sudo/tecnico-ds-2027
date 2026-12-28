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
        public List<Jogo> Listar()
        {
            return jogos;
        }

        [HttpGet("mais-jogado")]
        public Jogo MaisJogado()
        {
            return jogos.OrderByDescending(jogo => jogo.Horas).First();
        }
    }
}
