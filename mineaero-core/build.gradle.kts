plugins {
    java
    id("net.neoforged.moddev") version "2.0.149"
}

val mod_id: String by project
val mod_version: String by project
val mod_group: String by project
val neo_version: String by project

version = mod_version
group = mod_group
base {
    archivesName = mod_id
}

java {
    toolchain {
        languageVersion.set(JavaLanguageVersion.of(21))
    }
}

// Compile-only EMI API stubs (never packaged; see src/emiStub/java/README.md).
sourceSets.main {
    java.srcDir("src/emiStub/java")
}

tasks.jar {
    exclude("dev/emi/**", "dev/nolij/**", "mezz/**", "net/hecco/**")
}

neoForge {
    version = neo_version
    parchment {
        mappingsVersion = "2024.11.17"
        minecraftVersion = "1.21.1"
    }
    runs {
        create("client") {
            client()
        }
        create("server") {
            server()
            programArgument("--nogui")
        }
    }
    mods {
        register(mod_id) {
            sourceSet(sourceSets.main.get())
        }
    }
}

tasks.withType<JavaCompile>().configureEach {
    options.encoding = "UTF-8"
}

dependencies {
    testImplementation("org.junit.jupiter:junit-jupiter:5.10.1")
}

tasks.withType<Test>().configureEach {
    useJUnitPlatform()
}
