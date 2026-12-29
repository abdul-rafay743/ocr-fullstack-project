using Microsoft.AspNetCore.Mvc;

namespace frontend_aspnet_mvc.Controllers
{
    public class PpeController : Controller
    {
        public IActionResult Index()
        {
            return View();
        }
    }
}