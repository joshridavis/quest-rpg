using Quest.Core;

namespace Quest.Core.Tests;

public class Tests
{
    [Test]
    public void Test1()
    {
        string heroName = "hero";
        Hero hero = new(heroName, 10, 1, 1);
        Assert.That(hero.Name.Contains(heroName));
    }
}
