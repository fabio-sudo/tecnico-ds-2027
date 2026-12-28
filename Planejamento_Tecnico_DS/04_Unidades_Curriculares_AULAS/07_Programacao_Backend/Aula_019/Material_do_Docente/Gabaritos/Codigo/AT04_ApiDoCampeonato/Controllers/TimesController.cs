using ApiDoCampeonato.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace ApiDoCampeonato.Controllers
{
    [ApiController]
    [Route("api/times")]
    public class TimesController : ControllerBase
    {
        private List<Time> times = new List<Time>
        {
            new Time(1, "Azul", 7),
            new Time(2, "Verde", 4),
            new Time(3, "Laranja", 9),
            new Time(4, "Roxo", 1)
        };

        [HttpGet]
        public List<Time> Listar()
        {
            return times;
        }

        [HttpGet("lider")]
        public Time Lider()
        {
            return times.OrderByDescending(time => time.Pontos).First();
        }
    }
}
