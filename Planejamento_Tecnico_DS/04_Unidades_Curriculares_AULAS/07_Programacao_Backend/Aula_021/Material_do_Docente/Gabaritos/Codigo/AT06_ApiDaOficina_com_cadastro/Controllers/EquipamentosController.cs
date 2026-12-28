using ApiDaOficina.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace ApiDaOficina.Controllers
{
    [ApiController]
    [Route("api/equipamentos")]
    public class EquipamentosController : ControllerBase
    {
        private static int proximoId = 7;

        private static List<Equipamento> equipamentos = new List<Equipamento>
        {
            new Equipamento(1, "PRENSA-02", "Prensa", 2015),
            new Equipamento(2, "PRENSA-05", "Prensa", 2019),
            new Equipamento(3, "PRENSA-08", "Prensa", 2012),
            new Equipamento(4, "PRENSA-11", "Prensa", 2021),
            new Equipamento(5, "TORNO-01", "Torno", 2025),
            new Equipamento(6, "TORNO-02", "Torno", 2026)
        };

        [HttpGet]
        public List<Equipamento> Listar(string? tipo)
        {
            if (tipo == null)
            {
                return equipamentos;
            }

            return equipamentos.Where(equipamento => equipamento.Tipo == tipo).ToList();
        }

        [HttpGet("{id}")]
        public ActionResult<Equipamento> Buscar(int id)
        {
            Equipamento? achado = equipamentos.FirstOrDefault(equipamento => equipamento.Id == id);

            if (achado == null)
            {
                return NotFound();
            }

            return Ok(achado);
        }

        [HttpPost]
        public ActionResult<Equipamento> Cadastrar(NovoEquipamento novo)
        {
            Equipamento equipamento = new Equipamento(proximoId, novo.Nome, novo.Tipo, novo.Ano);
            equipamentos.Add(equipamento);
            proximoId++;

            return Created($"/api/equipamentos/{equipamento.Id}", equipamento);
        }
    }
}
