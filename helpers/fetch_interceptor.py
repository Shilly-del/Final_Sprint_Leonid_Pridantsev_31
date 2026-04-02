import json
from selenium.webdriver.support.ui import WebDriverWait

class FetchInterceptor:
    
    @staticmethod
    def inject(driver):
        """Внедряет перехватчик в браузер"""
        driver.execute_script("""
            window.responses = [];
            const originalFetch = window.fetch;
            window.fetch = function(url, options = {}) {
                return originalFetch(url, options).then(r => r.clone().text().then(text => {
                    window.responses.push({
                        url: url,
                        body: text,
                        method: options.method || 'GET'
                    });
                    return r;
                }));
            };
        """)
    
    @staticmethod
    def get_code(driver, timeout=10):
        """Ждет и возвращает число из api/v1/number"""
        wait = WebDriverWait(driver, timeout)
        
        response = wait.until(lambda d: d.execute_script("""
            const resp = window.responses.find(r => r.url.includes('api/v1/number'));
            return resp ? resp.body : null;
        """))
        
        data = json.loads(response)
        return data.get('code')
        