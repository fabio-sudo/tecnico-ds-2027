using ApiDaOficina.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace ApiDaOficina.Controllers
{
    [ApiController]
    [Route("api/ordens")]
    public class OrdensController : ControllerBase
    {
        private static int proximoNumero = 16;

        private static List<OrdemDeServico> ordens = new List<OrdemDeServico>
        {
            new OrdemDeServico(8, "PRENSA-02", "Sensor de temperatura falhando", StatusDaOrdem.Concluida, "Carla Dias", new DateOnly(2027, 8, 19)),
            new OrdemDeServico(9, "TORNO-01", "Vazamento de óleo", StatusDaOrdem.Concluida, "Davi Reis", new DateOnly(2027, 8, 20)),
            new OrdemDeServico(10, "PRENSA-08", "Barulho forte no motor", StatusDaOrdem.EmAndamento, "Carla Dias", null),
            new OrdemDeServico(11, "PRENSA-05", "Correia gasta", StatusDaOrdem.Aberta, null, null),
            new OrdemDeServico(12, "PRENSA-11", "Grade de proteção solta", StatusDaOrdem.EmAndamento, "Davi Reis", null),
            new OrdemDeServico(13, "TORNO-02", "Luz de aviso queimada", StatusDaOrdem.Aberta, null, null),
            new OrdemDeServico(14, "PRENSA-08", "Guias sem lubrificação", StatusDaOrdem.Aberta, null, null),
            new OrdemDeServico(15, "PRENSA-08", "Guias sem lubrificação", StatusDaOrdem.Aberta, null, null)
        };

        [HttpGet]
        public List<OrdemDeServico> Listar(StatusDaOrdem? status)
        {
            if (status == null)
            {
                return ordens;
            }

            return ordens.Where(ordem => ordem.Status == status).ToList();
        }

        [HttpGet("{numero}")]
        public ActionResult<OrdemDeServico> Buscar(int numero)
        {
            OrdemDeServico? achada = ordens.FirstOrDefault(ordem => ordem.Numero == numero);

            if (achada == null)
            {
                return NotFound();
            }

            return Ok(achada);
        }

        [HttpPost]
        public ActionResult<OrdemDeServico> Abrir(NovaOrdem nova)
        {
            OrdemDeServico ordem = new OrdemDeServico(proximoNumero, nova.Equipamento, nova.Problema, StatusDaOrdem.Aberta, null, null);
            ordens.Add(ordem);
            proximoNumero++;

            return Created($"/api/ordens/{ordem.Numero}", ordem);
        }
    }
}
