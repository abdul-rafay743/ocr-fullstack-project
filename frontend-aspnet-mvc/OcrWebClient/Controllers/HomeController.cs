using Microsoft.AspNetCore.Mvc;
using OcrWebClient.Models;
using System.Globalization;
using System.Net.Http.Headers;
using System.Text.Json;

namespace OcrWebClient.Controllers
{
    public class HomeController : Controller
    {
        private readonly IHttpClientFactory _httpClientFactory;

        public HomeController(IHttpClientFactory httpClientFactory)
        {
            _httpClientFactory = httpClientFactory;
        }

        public IActionResult Index() => View();

        [HttpPost]
        public async Task<IActionResult> Index(IFormFile file, float minConfidence = 0.5f)
        {
            if (file == null || file.Length == 0)
            {
                ViewBag.Error = "Please select a valid image file.";
                return View();
            }

            try
            {
                var client = _httpClientFactory.CreateClient("OcrClient");

                using var content = new MultipartFormDataContent();
                using var stream = file.OpenReadStream();
                using var streamContent = new StreamContent(stream);
                streamContent.Headers.ContentType = new MediaTypeHeaderValue(file.ContentType);
                content.Add(streamContent, "file", file.FileName);

                string confidenceParam = minConfidence.ToString(CultureInfo.InvariantCulture);

                var response = await client.PostAsync($"http://127.0.0.1:8000/ocr/process?min_confidence={confidenceParam}", content);

                if (response.IsSuccessStatusCode)
                {
                    var jsonString = await response.Content.ReadAsStringAsync();

                    // Enable case-insensitive JSON property matching
                    var options = new JsonSerializerOptions
                    {
                        PropertyNameCaseInsensitive = true
                    };

                    var viewModel = JsonSerializer.Deserialize<OcrResultViewModel>(jsonString, options);
                    return View(viewModel);
                }

                var errorResponseBody = await response.Content.ReadAsStringAsync();
                ViewBag.Error = $"Python API Error ({response.StatusCode}): {errorResponseBody}";
                return View();
            }
            catch (Exception ex)
            {
                ViewBag.Error = $"Connection Failed: {ex.Message}";
                return View();
            }
        }
    }
}