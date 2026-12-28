// AT07 — Complete o controller dos times.
// Em cada item, tire as duas barras (//) de UMA das linhas: a certa. Escolha a do item 1 antes de ligar pela primeira vez.
using AT07_CompleteOController.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace AT07_CompleteOController.Controllers
{
    [ApiController]

    // 1. O endereço desta coisa: /api/times
    //[Route("api/verTimes")]
    //[Route("api/times")]

    public class TimesController : ControllerBase
    {
        private List<Time> times = new List<Time>
        {
            new Time(1, "Azul", 7),
            new Time(2, "Verde", 4),
            new Time(3, "Laranja", 9),
            new Time(4, "Roxo", 1)
        };

        // 2. Este método atende o GET
        //[HttpGet]
        //[HttpPost]

        public List<Time> Listar()
        {
            return times;
        }

        // 3. O endereço do líder: /api/times/lider
        //[HttpGet("lider")]
        //[HttpGet("/lider")]

        // 4. Quem tem mais pontos
        //public Time Lider() { return times.OrderBy(time => time.Pontos).First(); }
        //public Time Lider() { return times.OrderByDescending(time => time.Pontos).First(); }
    }
}
